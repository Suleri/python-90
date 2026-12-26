from pathlib import Path




registrations = [
    "ana.lopez@example.com",
    "Ben.Kim@example.com",
    "  carla.n@example.com",
    "ana.lopez@example.com",
    "david.r@example.com",
    "BEN.KIM@example.com",
    "erin.w@example.com",
    "frank.o@example.com ",
    "amber.riaz@hotmail.com",
    "sabrina.m@example.com",
    "nus.j@gmail.com",
    "   nus.j@gmail.com   "
]


attendees = [
    "ben.kim@example.com",
    "Erin.W@example.com",
    "gina.p@example.com",
    "ana.lopez@example.com",
    "amber.riaz@hotmail.com",
    "amber.riaz@hotmail.com"
]
watch_minutes = [
    ("ben.kim@example.com", 42),
    ("erin.w@example.com", 15),
    ("gina.p@example.com", 58),
    ("ana.lopez@example.com", 31),
    ("sabrina.m@example.com", 29),
    ("nus.j@gmail.com", 45)
]

def clean_email(email):
    return email.strip().lower()

def unique_emails(emails):
    return list(dict.fromkeys(clean_email(e) for e in emails))

def range_of_time(watch_minutes):
    all_minutes = []
    for email, minutes in watch_minutes:
       all_minutes.append(minutes)
    return (min(all_minutes), max(all_minutes))

def main():
    folder_name = Path("output")
    folder_name.mkdir(exist_ok=True)
    input_file = folder_name / "input.txt"
    input_file.write_text("This is a test file.\nIt has multiple lines.\nThis is the third line.\n")
    cleaned_registrations = set(unique_emails(registrations))
    cleaned_attendees = set(unique_emails(attendees))
    watch_range = range_of_time(watch_minutes)
    print("Number of unique registrations:", len(cleaned_registrations))
    print("Unique Registrations:", cleaned_registrations)
    print("Number of unique attendees:", len(cleaned_attendees))
    print("Unique Attendees:", cleaned_attendees)
    print("People who attended but did not register:", cleaned_attendees - cleaned_registrations)
    print("People who registered but did not attend:", cleaned_registrations - cleaned_attendees)
    print("the range of time watched by each attendee:", watch_range)
    updated_registrations = unique_emails(registrations)
    with open(input_file, "a") as f:
         f.write("Registrations:\n")
         for email in updated_registrations:
             f.write(email + "\n")

main()