import json
import os
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import db
import pricing

LM_STUDIO_URL = "http://127.0.0.1:1235"

def detect_provider(model_name: str) -> str:
    m = model_name.lower()
    if "claude" in m:
        return "anthropic"
    if "gpt" in m:
        return "openai"
    if "gemini" in m or "gemma" in m:
        return "google"
    return "lmstudio"

def calc_gpt4_cost(in_tok: int, out_tok: int) -> float:
    try:
        prices = pricing.load_prices()
        gpt4 = prices.get("gpt-4", {})
        in_rate = gpt4.get("input", gpt4.get("input_per_1k", 0.03))
        out_rate = gpt4.get("output", gpt4.get("output_per_1k", 0.06))
        return (in_tok / 1000.0) * in_rate + (out_tok / 1000.0) * out_rate
    except Exception:
        return (in_tok / 1000.0) * 0.03 + (out_tok / 1000.0) * 0.06

class ProxyHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_json(self, code: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            html_path = os.path.join(os.path.dirname(__file__), "dashboard.html")
            with open(html_path, "rb") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
            return

        if self.path == "/api/summary":
            conn = db.init_db()
            cur = conn.cursor()
            cur.execute("SELECT id, timestamp, provider, model, input_tokens, output_tokens, source FROM requests ORDER BY id DESC")
            rows = cur.fetchall()
            conn.close()

            total_in = sum(r[4] or 0 for r in rows)
            total_out = sum(r[5] or 0 for r in rows)
            cloud_cost = calc_gpt4_cost(total_in, total_out)
            recent = [
                {
                    "id": r[0], "timestamp": r[1], "provider": r[2],
                    "model": r[3], "input_tokens": r[4], "output_tokens": r[5], "source": r[6]
                }
                for r in rows[:20]
            ]
            self._send_json(200, {
                "total_requests": len(rows),
                "total_input_tokens": total_in,
                "total_output_tokens": total_out,
                "cloud_cost_usd": round(cloud_cost, 4),
                "total_saved_usd": round(cloud_cost, 4),
                "recent": recent,
            })
            return

        # Forward /v1/models and other GET routes to LM Studio
        try:
            with urllib.request.urlopen(LM_STUDIO_URL + self.path) as resp:
                data = resp.read()
                self.send_response(resp.status)
                self.send_header("Content-Type", resp.headers.get("Content-Type", "application/json"))
                self.end_headers()
                self.wfile.write(data)
        except Exception as e:
            self._send_json(502, {"error": str(e)})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length)

        if self.path != "/v1/chat/completions":
            self._send_json(404, {"error": "Not found"})
            return

        try:
            req_json = json.loads(raw_body.decode("utf-8"))
            model = req_json.get("model", "unknown")
            is_stream = bool(req_json.get("stream", False))

            if is_stream:
                req_json["stream_options"] = {"include_usage": True}

            forward_bytes = json.dumps(req_json).encode("utf-8")
            req = urllib.request.Request(
                LM_STUDIO_URL + "/v1/chat/completions",
                data=forward_bytes,
                headers={"Content-Type": "application/json"},
                method="POST",
            )

            in_tokens, out_tokens = 0, 0
            with urllib.request.urlopen(req) as resp:
                if is_stream:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream")
                    self.send_header("Cache-Control", "no-cache")
                    self.end_headers()
                    for raw_line in resp:
                        self.wfile.write(raw_line)
                        self.wfile.flush()
                        line = raw_line.decode("utf-8", errors="ignore").strip()
                        if line.startswith("data: ") and line != "data: [DONE]":
                            try:
                                chunk = json.loads(line[6:])
                                usage = chunk.get("usage")
                                if usage:
                                    in_tokens = usage.get("prompt_tokens", in_tokens)
                                    out_tokens = usage.get("completion_tokens", out_tokens)
                            except Exception:
                                pass
                else:
                    res_bytes = resp.read()
                    res_json = json.loads(res_bytes.decode("utf-8"))
                    usage = res_json.get("usage", {})
                    in_tokens = usage.get("prompt_tokens", 0)
                    out_tokens = usage.get("completion_tokens", 0)
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.end_headers()
                    self.wfile.write(res_bytes)

            if in_tokens > 0 or out_tokens > 0:
                conn = db.init_db()
                db.log_request(conn, detect_provider(model), model, in_tokens, out_tokens, "local")
                conn.close()
                print(f"[LOGGED] {model} | in={in_tokens} out={out_tokens}")
        except Exception as e:
            self._send_json(500, {"error": str(e)})

if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 1236), ProxyHandler)
    print("Token Proxy + Dashboard running at http://localhost:1236")
    server.serve_forever()
