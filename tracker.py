import argparse
import db
import pricing
import report


def main():
    parser = argparse.ArgumentParser(description="Token tracker")
    sub = parser.add_subparsers(dest="cmd", required=True)

    log = sub.add_parser("log", help="Record one AI request")
    log.add_argument("provider")
    log.add_argument("model")
    log.add_argument("input_tokens", type=int)
    log.add_argument("output_tokens", type=int)
    log.add_argument("--source", default="local", choices=["local", "web"])

    rep = sub.add_parser("report", help="Show usage and savings")
    rep.add_argument("--compare", default="gpt-4")

    args = parser.parse_args()
    conn = db.init_db()

    if args.cmd == "log":
        db.log_request(conn, args.provider, args.model,
                       args.input_tokens, args.output_tokens, args.source)
        print("Logged.")
    else:
        report.print_report(conn, pricing.load_prices(), args.compare)


if __name__ == "__main__":
    main()