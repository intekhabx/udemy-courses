import datetime


message = input("What's your today's learining: ").strip();

rating = input("rate your productivity today (1-5): ").strip();

if (len(rating) < 1):
  rating = "-";
elif(float(rating) < 1):
  rating = 1;
elif (float(rating) > 5):
  rating = 5;


today_date = datetime.datetime.today();


formatted_message = f"\n📅{today_date}\n{message}\nProductivity rating: {rating}\n"

with open("learning_journal.txt", "a") as f:
  f.write(formatted_message);
  print("Your entry is saved successfully");
