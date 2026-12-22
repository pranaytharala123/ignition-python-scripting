"""Ignition SCADA alarm summary example.

Run from an Ignition Gateway or Vision/Perspective script scope
where the system.* scripting functions are available.
"""


def get_active_alarm_summary(display_path_filter=None):
    """Return active/unacknowledged alarm counts by priority."""
    alarms = system.alarm.queryStatus()
    summary = {"total": 0, "unacknowledged": 0, "by_priority": {}}
    for alarm in alarms:
        if display_path_filter and display_path_filter not in str(alarm.getDisplayPath()):
            continue
        priority = str(alarm.getPriority())
        summary["total"] += 1
        summary["by_priority"][priority] = summary["by_priority"].get(priority, 0) + 1
        if not alarm.isAcked():
            summary["unacknowledged"] += 1
    return summary


def write_summary_to_tags(summary, base_path="[default]AlarmSummary"):
    """Publish the summary to memory tags for HMI display."""
    paths = [base_path + "/Total", base_path + "/Unacknowledged"]
    values = [summary["total"], summary["unacknowledged"]]
    system.tag.writeBlocking(paths, values)


if __name__ == "__main__":
    result = get_active_alarm_summary()
    write_summary_to_tags(result)
    print(result)
