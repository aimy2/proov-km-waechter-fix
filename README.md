# The Legacy Fix — a ProoV Guided Project, powered by IBM Bob

This repo is the starting point of [The Legacy Fix](https://goproov.com/explore/experience-legacy-fix), a ProoV
challenge. You are fixing **KM-Wächter**, the service that decides when each of Vossberg
Mobility's 6,000 cars needs a service and prints the nightly fleet-health report. It has
hidden bugs, several tests fail, and the code is written in an old style. Your job is to
fix and modernize it — with IBM Bob (or another AI coding agent; another agent works just
as well) doing the heavy lifting while you direct and audit it.

> **Fictional company disclaimer.** Vossberg Mobility and KM-Wächter are invented for
> teaching and are labelled as such in-app. They are not a real company. Industry figures
> referenced in the accompanying brief come from public sources.

## How to run

You do not need Python installed to do this task — your AI agent can run all of this for
you. If you do want to run it yourself, you need `python3`:

```
pip install pytest pandas
pytest          # the test suite (currently red)
python verify.py  # your acceptance check: is the job actually done?
```

The test suite is **red on purpose** — that is the starting point of the task, not a bug in
this template.

## What's in this repo

- **`TASK.md`** — your mission brief. Read this first; it has every step of the task,
  what NOT to change, and how to hand the work back in.
- **`verify.py`** — your own acceptance check. It does not grade you — it tells you,
  mechanically, whether the job is actually done, so "finished" is something you checked
  rather than something your AI agent told you. Run `python verify.py` before you hand in.
- **`km_wachter.py` / `fleet_report.py`** — the two core modules with the hidden bugs.
- **`config_loader.py` / `fleet_utils.py` / `log_util.py`** — 2013-era helper modules: dated
  style, dead code, and at least one more quiet problem no test catches.
- **`settings.cfg`** — the maintenance rules, read at runtime. The values must not change.
- **`test_km_wachter.py` / `test_fleet_report.py`** — the test suite (currently red).
- **`analyze.py`** — the "make it smarter" capstone: a data-driven breakdown-risk analysis.
- **`fleet_history.csv`** — 120 labelled cars for the analysis step.
- **`NOTES.md`** — write this yourself: what your AI agent got wrong that you caught.

## Fleet Pulse — the live dashboard

One browser page that shows which cars need a service, built on the real KM-Wächter rules.
Cars at or over the 80 percent limit are marked **SERVICE DUE**, and a car with no last-service
reading shows as "no reading" instead of crashing the page. See [`PITCH.md`](PITCH.md) for who
it is for.

![Fleet Pulse dashboard showing 5 cars, 3 due for service, and a wear bar for each car]<img width="1256" height="872" alt="Screenshot 2026-12-28 114700" src="https://github.com/user-attachments/assets/c4437c5f-ad7b-42bf-b583-1ca5b13bc8b3" />)

```
python pulse.py serve    # then open http://127.0.0.1:8000
python pulse.py          # the same status as plain text
```

It needs only Python 3.10 or newer, with nothing else to install.


---

This challenge is part of the ProoV project "The Legacy Fix" — https://goproov.com/explore/experience-legacy-fix
