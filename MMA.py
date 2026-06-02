Age = input("What is your age? ").strip()
Age = int(Age)

unit = input("please choose a unit (months/weeks/days/hours/minutes/seconds): ").strip().lower()

monthes = Age * 12
weeks = monthes * 4
days = Age * 365
hours = days * 24
minutes = hours * 60
seconds = minutes * 60
if unit == "months":
    print(f"Your age in monthes is: {monthes:,}")
elif unit == "weeks":
    print(f"Your age in weeks is: {weeks:,}")
elif unit == "days":
    print(f"Your age in days is: {days:,}")
elif unit == "hours":
    print(f"Your age in hours is: {hours:,}")
elif unit == "minutes":
    print(f"Your age in minutes is: {minutes:,}")
elif unit == "seconds":
    print(f"Your age in seconds is: {seconds:,}")