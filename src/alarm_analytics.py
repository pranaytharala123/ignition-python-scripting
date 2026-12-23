"""Alarm/downtime analytics shared by local tests and Ignition scripts."""
from collections import Counter
from datetime import datetime

def parse_time(value): return datetime.fromisoformat(value)

def summarize(rows):
    valid=[r for r in rows if r.get("quality","Good")=="Good"]
    counts=Counter(r["alarm"] for r in valid)
    durations={}
    for r in valid:
        seconds=(parse_time(r["cleared_at"])-parse_time(r["active_at"])).total_seconds()
        durations[r["alarm"]]=durations.get(r["alarm"],0)+seconds
    total=sum(counts.values()) or 1
    pareto=[{"alarm":name,"count":count,"percent":round(100*count/total,1),
             "duration_minutes":round(durations[name]/60,1)}
            for name,count in counts.most_common()]
    return {"total_alarms":sum(counts.values()),"ignored_bad_quality":len(rows)-len(valid),"pareto":pareto}
