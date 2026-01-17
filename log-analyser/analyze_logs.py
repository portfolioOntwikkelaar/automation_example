from pathlib import Path
import pandas as pd
import re

logfile = Path("app.log")

pattern = re.compile(
    r"(?P<datum>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<tijd>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>INFO |WARNING|ERROR)\s+"
    r"(?P<message>.+)"
)

rows = []

with logfile.open(encoding="utf-8") as f:
    for line in f:
        m = pattern.match(line)
        if m:
            rows.append(m.groupdict())

df = pd.DataFrame(rows)

if df.empty:
    raise SystemExit("Geen geldige logregels gevonden")

#analyse
summary = df["level"].value_counts()

#opslaan
df.to_csv("logs_parsed.csv", index=False)
summary.to_csv("logs_summary.csv")

print("Analyse klaar")
print(summary)