# Tag structure used for alarm reporting

```text
[default]Packaging
├── Commands
│   ├── Start
│   └── Stop
├── Status
│   ├── Running
│   ├── Faulted
│   └── State
├── Alarms
│   ├── Jam
│   └── MotorFault
└── Historian
    ├── AlarmCount
    └── DowntimeMinutes
```

Commands are kept separate from feedback/status tags. Alarm reporting uses active and cleared timestamps and ignores bad-quality records.
