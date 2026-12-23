import csv, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/"src"))
from alarm_analytics import summarize
rows=list(csv.DictReader(open(Path(__file__).parent/"data/alarms.csv")))
print(json.dumps(summarize(rows),indent=2))
