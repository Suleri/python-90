"""Day 11: export the webinar follow-up report to files."""

from datetime import datetime
from pathlib import Path
no_shows = ["carla.n@example.com", "david.r@example.com", "frank.o@example.com"]
stats = {"unique": 6, "attended": 3, "no_shows": 3, "walk_ins": 1, "rate": 0.5}


out = Path("output") #set folder name
out.mkdir(exist_ok=True) #create folder if it doesn't exist also set exist_ok to True to avoid error if folder already exists
no_shows_path = out/"no_shows.txt" #set file name
with open(no_shows_path, "w") as f:
    for email in no_shows:
        f.write(email + "\n")
print(f"Wrote {no_shows_path} ({len(no_shows)} emails)")

report = f"""Webinar follow-up report
Unique registrants: {stats['unique']}
Attended: {stats['attended']}
No-shows: {stats['no_shows']}
Walk-ins: {stats['walk_ins']}
Show-up rate: {stats['rate']:.0%}
"""
report_path = out / "report.txt"
report_path.write_text(report)
with open(report_path, "a") as f:
    f.write("123456")
