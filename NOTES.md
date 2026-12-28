# What I checked, and what the agent got wrong

## What the agent got wrong

- **It could not run anything at first.** Python was not installed on this machine, so the agent's first
  "the tests fail because..." answer was traced by hand, not run. It said so, then set up a portable
  Python 3.12 and ran pytest for real. The real output matched the hand trace (3 failed, 0 passed),
  but I only trusted it once I saw the pytest output with my own eyes.
- **Its modernisation went too far on dead code.** When it rewrote `fleet_utils.py` it quietly changed
  what `format_percent` does (it used to cut 59.7 to 59, the rewrite rounded to 60) and it rewrote the
  body of `chunk_list`, which nobody asked for. Reading the diff caught it, and both were put back.
  Lesson: "modernise the style" must not change behaviour, even in code nobody calls.
- **Fixing the division was not enough.** The report still printed the average with `%d`, so even a
  correct 59.67 would have shown as 59. The fix needed the print format changed too.
- **A rounding mismatch slipped through on the dashboard.** My screenshot of Fleet Pulse shows 109.3%
  average wear, while the terminal report prints 109.2% for the same fleet (the true value is 109.25;
  JavaScript rounds up, Python rounds to even). It is small and not fixed yet.
- **The "one wrong number" was the miles factor.** `MILES_PER_KM = 1.609` is kilometres per mile, so
  the UK partner distance was inflated about 2.6 times. No test covered it, and the comment
  "Nicht anfassen" (do not touch) hid it. Only `verify.py` noticed.

## What I checked before I accepted its work

- I ran `pytest` before and after: 3 failed, 0 passed before; 6 passed after (the 3 original tests
  plus 3 I added: missing reading, average keeps its decimals, wear keeps its decimals).
- I ran `python verify.py` and read every line of its output, not just the last one.
- The wear bug: 14,900 of 15,000 km now reads 99.3% and is flagged.
- The 80 percent rule is untouched: 11,999 km is not flagged and 12,000 km is, which is exactly 80 percent
  of 15,000. `git diff` shows no change to `settings.cfg`, and `verify.py` confirms both 15000 and 80.
- A car with no reading is not flagged, does not crash the report, and is left out of the average
  because its wear is unknown. That was a design choice, and I wrote it into the test.

## What the data actually said

- I assumed older, higher-mileage cars break down more. The data says no. Cars that broke down average
  53,448 km and 5.88 years; cars that did not average 53,302 km and 5.89 years. That is no difference at all.
- What does separate them: km since the last service (11,678 vs 7,261, about one standard deviation),
  then average daily km (160 vs 131) and load factor (0.60 vs 0.51). Daily km and load move together
  (correlation 0.88), so they are mostly one signal: how hard the car is used.
- The risk score in `analyze.py` uses only those three columns. 16 of the 26 cars that broke down land
  in its top 30 (chance would give about 6). One honest limit: I scored the same 120 cars I learned
  the weights from, so the real accuracy on new cars would likely be lower.
- The history file has bad rows too: 4 cars show more km since service than their odometer, which is impossible.

## Added notes

Bob fixed the errors like the right division and getting the 
decimal part and also the miles coversion with 6 instead of 1 
.and i ran all the tests they passed 6 of them with 11/11 of verify.py.
with that i decided to build live dashboard webpage with bob and it did perfectly and added the screenshot in the readme too.

