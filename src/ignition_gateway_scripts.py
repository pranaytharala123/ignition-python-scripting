# Ignition Gateway scope adapter. `system` is provided by Ignition at runtime.
def active_alarm_dataset():
    alarms = system.alarm.queryStatus(state=["ActiveUnacked", "ActiveAcked"])
    rows = [[a.getName(), str(a.getPriority()), a.getActiveTime()] for a in alarms]
    return system.dataset.toDataSet(["Alarm", "Priority", "ActiveTime"], rows)
