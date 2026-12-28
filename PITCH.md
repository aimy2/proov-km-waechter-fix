# Fleet Pulse

*One page that shows, at a glance, which cars in your fleet need a service, and why.*

Built on top of KM-Waechter, the service rule engine that watches 6,000 cars for Vossberg Mobility
(a fictional company, invented for teaching).

## Who it is for

- **Fleet managers** who today get a plain text report every night and have to explain it to their boss.
- **Workshop planners** who need to know which cars are coming in and how worn they are.
- **Small fleets and leasing teams** who have a list of cars and odometer readings, but no dashboard.

## What it does

- Shows every car with a wear bar, most worn first, and a white line at the service warning limit.
- Flags cars that have used 80% or more of their 15,000 km service interval.
- Shows cars with no last-service reading as **"no reading"** instead of guessing, hiding them, or crashing.
- Lets anyone paste or drop their own fleet file and see the result immediately.
- Uses the **real KM-Waechter rules**, not a copy. The page cannot disagree with the nightly report.

## What it is worth

- **Time:** the answer to "which cars need a service?" is one glance instead of reading a report.
- **Trust:** no more silently wrong numbers. The wear bug (a car at 14,900 of 15,000 km showed 0% and was never flagged)
  and the missing-reading bug (a car with no reading was flagged as 600% worn) are fixed and covered by tests.
- **Honesty about gaps:** cars with missing data are visible, so someone can go and fix the data.
- **Low cost to run:** it is one small Python program and one HTML page, with nothing to install beyond Python.

## What it is not (yet)

It reads a file you give it. It does not yet pull live data, send alerts, or predict breakdowns.
See the next-upgrade ideas in the project conversation: Risk Radar (breakdown-risk scores from the history data)
is the natural next step.

## Run it

```
python pulse.py serve
```

Then open http://127.0.0.1:8000. For a text-only version: `python pulse.py`.
