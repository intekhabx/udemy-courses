YEARS_IN_DAYS = 365.25

age = float(input("Enter you age in years: ").strip());

total_days = YEARS_IN_DAYS * age;
total_hours = total_days * 24;
total_minutes = total_hours * 60;

print("You are approximately: ");
print(f" - {total_days} days old")
print(f" - {total_hours} hours old")
print(f" - {total_minutes} minutes old")

