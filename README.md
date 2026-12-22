# uac-token-tracker

Counts how many tokens my AI models use and what that usage would have cost on a paid cloud API. It sits between my apps and LM Studio as a local proxy, logs every request to SQLite, and shows the totals on a small web dashboard.

## What it does

- **Proxy:** forwards OpenAI-style requests to LM Studio and records the model, input tokens and output tokens of each reply
- **Dashboard:** `http://localhost:1236` shows usage per model and the money saved by running models locally
- **Command line:** log a request by hand or print a cost report
- **Pricing:** per-model prices live in `pricing.json`, so new models are one line to add

## Run it

Python 3, no packages to install.

```
python proxy_web.py                                  # proxy + dashboard on port 1236
python tracker.py log lmstudio qwen 1200 450         # log one request by hand
python tracker.py report --compare gpt-4             # print actual vs would-have cost
```

Point your app's OpenAI base URL at `http://localhost:1236/v1` instead of LM Studio's own port.

## Files

```
proxy_web.py    proxy server and dashboard API
tracker.py      command line entry point
db.py           SQLite storage (usage.db, git-ignored)
pricing.py      cost math
report.py       cost report
dashboard.html  the dashboard page
```
