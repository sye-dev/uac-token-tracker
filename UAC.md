# MASTER BLUEPRINT: Unified AI Command Center & I.T. Wealth Sprint
**Builder:** John Patrick Salvador (BSIT-2D) | **Hardware:** Ryzen 5 5600G + RX 9060 XT 16GB + 32GB RAM
**Sprint Window:** December 17, 2026 – January 4, 2027 (First Monday of 2027) | **Daily Grind:** 10–12 Hours/Day

---

## 1. The North Star: Why We Are Building This
* **The Goal:** Build real technical leverage and long-term wealth through I.T. engineering, AI automation, and visual product presentation—not by trading hours for cheap copy-paste gigs.
* **The Market Gap:** Existing token trackers (like TokenTracker) read cloud CLI logs (Copilot, Cline, Cursor) but miss local models, while local runners (like LM Studio) lack deep multi-model cost analytics, custom UI ownership, and cross-provider routing in one place.
* **The Proof-of-Work Asset:** While college is on break, I am upgrading my local `token-tracker` proxy into a **downloadable desktop + web application**—an **All-in-One Local & Cloud AI Command Center + Custom AI Chat UI**—paired with a 3D Blender showcase and a DaVinci Resolve launch video.

---

## 2. Product Vision: What We Are Building
**Working Title:** *LocalPulse / OmniDeck AI* (Unified Multi-AI UI & Token Telemetry Desktop App)

### Core Features (`v1` -> `v3`)
1. **Multi-Provider AI Hub (`v1`):** Connect unlimited local endpoints (LM Studio `:1235`, Ollama `:11434`, custom proxies) and optional cloud API keys in one config panel so every AI model on my PC routes through a single engine.
2. **Owned Custom AI Chat UI (`v1`):** A fast, minimalist dark-mode chat interface (`chat.html`) where I control the system prompts, model switcher (`Qwen 3.6 35B`, `Gemma 4 12B`, cloud models), live tokens-per-second speed, and permanent SQLite chat history (`chats.db`).
3. **Live Token & Savings Telemetry (`v2`):** Real-time dashboard (`dashboard.html`) tracking input/output tokens, cached tokens, GPU money saved vs. cloud APIs, per-model leaderboards, and a daily usage bar chart / activity heatmap.
4. **Downloadable Desktop App (`v3`):** Wrap the Python server + HTML/CSS/JS frontend inside a native desktop window using `pywebview` and compile it with `PyInstaller` into a standalone `.exe` release on GitHub so anyone can download and run it without touching a terminal.

---

## 3. System Architecture (The Blueprint)
```text
+-------------------------------------------------------------------+
|               NATIVE DESKTOP WINDOW (pywebview) / BROWSER         |
|  [ Custom AI Chat UI ]   [ Telemetry Dashboard ]   [ Model Hub ]  |
+---------------------------------+---------------------------------+
                                  |  HTTP / JSON (fetch API)
                                  v
+-------------------------------------------------------------------+
|                 PYTHON CORE ENGINE (Port 1236)                    |
|  1. /v1/chat/completions  --> Forwards to active Local/Cloud AI   |
|  2. Token Interceptor     --> Parses exact prompt & output tokens |
|  3. /api/stats & /api/chats -> Serves analytics & chat history    |
+----------------+----------------------------------+---------------+
                 |                                  |
                 v                                  v
+---------------------------------+  +------------------------------+
|     SQLITE STORAGE (.db)        |  |     AI MODEL BACKENDS        |
|  - usage.db (tokens, savings)   |  |  - LM Studio (Port 1235)     |
|  - chats.db (sessions, prompts) |  |  - Ollama / Cloud APIs       |
+---------------------------------+  +------------------------------+
