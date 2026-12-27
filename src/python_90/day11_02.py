"""Day 11: export the webinar follow-up report to files."""

from datetime import datetime
from pathlib import Path

# Results from Day 10
no_shows = ["carla.n@example.com", "david.r@example.com", "frank.o@example.com"]
stats = {"unique": 6, "attended": 3, "no_shows": 3, "walk_ins": 1, "rate": 0.5}

# 1. Create the output folder (no error if it already exists)
out = Path("output")
out.mkdir(exist_ok=True)

# 2. Write the no-show list, one email per line ("w" replaces the file)
no_shows_path = out / "no_shows.txt"
with open(no_shows_path, "w") as f:
    for email in no_shows:
        f.write(email + "\n")
print(f"Wrote {no_shows_path} ({len(no_shows)} emails)")

# 3. Write the summary in one go with write_text()
report = f"""Webinar follow-up report
Unique registrants: {stats['unique']}
Attended: {stats['attended']}
No-shows: {stats['no_shows']}
Walk-ins: {stats['walk_ins']}
Show-up rate: {stats['rate']:.0%}
"""
report_path = out / "report.txt"
report_path.write_text(report)
print(f"Wrote {report_path}")

# 4. Read the list back line by line to verify it
read_back = []
with open(no_shows_path) as f:
    for line in f:
        read_back.append(line.strip())
print(f"Read back {len(read_back)} emails: {', '.join(read_back)}")

# 5. Append one timestamped line per run ("a" adds to the end)
log_path = out / "run_log.txt"
with open(log_path, "a") as f:
    f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} report generated\n")
print("Run log entries:", len(log_path.read_text().splitlines()))

# 6. List the files with their sizes
print("Files in output/:")
for path in sorted(out.glob("*.txt")):
    print(f"  {path.name:<14}{path.stat().st_size} bytes")