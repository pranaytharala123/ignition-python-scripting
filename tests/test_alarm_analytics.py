import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from alarm_analytics import summarize
class Tests(unittest.TestCase):
 def test_pareto_and_bad_quality(self):
  rows=[{"alarm":"Jam","active_at":"2026-01-01T00:00:00","cleared_at":"2026-01-01T00:03:00","quality":"Good"},
        {"alarm":"Jam","active_at":"2026-01-01T01:00:00","cleared_at":"2026-01-01T01:02:00","quality":"Good"},
        {"alarm":"Bad","active_at":"2026-01-01T02:00:00","cleared_at":"2026-01-01T02:01:00","quality":"Bad"}]
  result=summarize(rows)
  self.assertEqual(result["total_alarms"],2); self.assertEqual(result["ignored_bad_quality"],1)
  self.assertEqual(result["pareto"][0]["duration_minutes"],5.0)
if __name__=="__main__": unittest.main()
