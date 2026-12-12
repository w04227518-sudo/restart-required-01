import os

line = (
    "Restart required: we waited for your unsaved report and 47 open tabs "
    "to install an update that only moves Settings and breaks your "
    "printer. [Restart now] [Snooze till your presentation]"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
