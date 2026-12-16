# BUILDER OPERATING SYSTEM: Prompt Discipline, Bug Ownership & Daily Mastery

## 1. The Standard (Why This Keeps Me Ahead of Other Students)
Most students fall into two traps: either they memorize theory without shipping real software, or they blindly paste AI code they cannot read or fix. I operate in the middle:
* **I design the system and write the spec.**
* **AI accelerates the typing.**
* **I read every line, fix my own bugs first, and drill the core mechanics daily.**

---

## 2. The S.C.O.P.E. Prompt Formula (Zero-Flaw Prompting)
A bad prompt (*"make a settings page for my tracker"*) produces bloated, broken code. Before pressing Enter in Continue or Cloud AI, every prompt must include all five parts of **S.C.O.P.E.**:

1. **S — Single Target:** Name the exact 1–2 files or single function to create or edit.
2. **C — Context & Stack:** State the exact runtime, port, and libraries (e.g., `Python 3`, standard `http.server`, `sqlite3`, vanilla JS, port `1236`).
3. **O — Outcome (Input -> Process -> Output):** Define the exact JSON payload, database columns, or UI behavior expected.
4. **P — Prohibitions (Guardrails):** State what the AI is **forbidden** to do (e.g., *"No third-party pip packages, do not touch unrelated functions, keep it under 50 lines"*).
5. **E — Edge Cases & Verification:** Define what happens when data is missing/invalid and how I will test it.

### Copy-Paste Prompt Template
> **Target:** `[filename.py / filename.js]`
> **Stack:** `[Python standard library / Vanilla JS / SQLite]`
> **Goal (Input -> Process -> Output):** When `[trigger/request]` happens with `[exact input format]`, process `[exact logic]` and return/render `[exact output format]`.
> **Rules:** Keep under `[X]` lines. Do not add external libraries. Do not rewrite existing working code.
> **Edge Case & Test:** If `[bad/empty input]` occurs, handle it by `[fallback behavior]`. Tell me the exact command or click to verify it works.

---

## 3. The "I Fix It First" Debugging Rule (No Blind Error Pasting)
When an error appears in PowerShell or the browser DevTools (`F12`), **I am banned from pasting the error into AI for the first 5 minutes.** I run this 4-step protocol first:

1. **Read the Exact Crash Line:** Look at the bottom of the traceback—name the exact error type (`KeyError`, `TypeError`, `sqlite3.OperationalError`, `404`) and the exact line number.
2. **Write My Hypothesis:** Before changing code, state in one sentence *why* it broke (e.g., *"Line 58 crashed because `usage` is missing when LM Studio streams a reply"*).
3. **Inspect the Raw Data:** Add one temporary `print("DEBUG:", variable)` or `console.log(data)` right above the failing line and run it again to see what value is actually inside.
4. **Attempt the Patch Myself:** Try fixing it by hand first. Only if I am still stuck after 10 minutes do I ask AI—and I send **my hypothesis + only the 15 lines around the bug**, never the whole file.

---

## 4. The Build-Linked Daily Drill Engine (Learn New Things + Master Basics)
Instead of doing random tutorials disconnected from my goals, **every single day I extract one 30-minute drill directly from what I just built**, then push it one notch higher:

### Step 1: Extract Today's Core Mechanic (5 Mins)
Pick **one** specific building block used in today's session:
* *Example (Building Multi-Provider Routing):* Reading/writing a JSON config file (`json.load` / `json.dump`) and looping through dictionary keys.
* *Example (Building Chat History):* Creating a SQLite table with timestamps and querying the last 20 rows (`SELECT ... ORDER BY id DESC LIMIT 20`).
* *Example (Building Custom Chat UI):* Handling an async `fetch()` POST request, disabling the Send button while waiting, and rendering a new DOM element.

### Step 2: Calculator-Off Rebuild (15 Mins)
Close Continue (`Ctrl + L`), open `scratch/daily_drill.py` (or `scratch/daily_drill.js`), and **write that exact mechanic from scratch** without looking at my main project files. If I forget syntax, check official Python/MDN docs—never an LLM.

### Step 3: Level-Up Twist (10 Mins)
Once the basic drill runs cleanly, add **one new skill I haven't used yet** on top of it:
* Wrap it in `try / except` with a custom error message.
* Turn a repeated block into a clean reusable function with parameters.
* Save or export the result to a local `.json` or `.csv` file.

---

## 5. Daily Habit Checklist (Run Every Day Before Sleeping)
- [ ] **Blueprint Check:** Did I write a S.C.O.P.E. prompt before generating code today?
- [ ] **Line-by-Line Audit:** Can I explain every function I committed to Git today in plain English?
- [ ] **Bug Ownership:** Did I read the traceback, print variables, and try fixing errors myself before asking AI?
- [ ] **30-Min Build-Linked Drill:** Did I close AI and rebuild today's core mechanic + one new twist from scratch?
- [ ] **Save-State & Git Commit:** Did I commit working code to Git and log today's 4-line update in `PROGRESS.md`?
