# Ignition Python Scripting

Small scripts I use for checking alarm history. The main part calculates how many times an alarm came, total active time and percentage of total alarms. Bad quality records are ignored.

`src/alarm_analytics.py` is normal Python, so I can test it locally. `src/ignition_gateway_scripts.py` has the Ignition Gateway part using `system.alarm.queryStatus`.

## Run

```bash
python3 run_demo.py
python3 -m unittest discover -s tests -v
```

Sample data is in `data/alarms.csv`. It is only test data.

TODO: add shift-wise summary and export to Excel.
## Evidence

- `evidence/sample-alarm-screen.png`
- `evidence/test-record.md`
- `evidence/test-results.txt`
