total_person = int(input("How many people are in your group?: ").strip());

names = [];

for i in range(total_person):
  name = input(f"Enter Person{i+1} name: ").strip();
  names.append(name);

total_bill = float(input("Enter your total bill amount: ").strip());

each_person_share = total_bill / total_person;


print("\nTotal Bill: Rs.", total_bill);
print("People: ", [name for name in names]);
print("Each Person Owes: Rs.", each_person_share);
print("\nFinal Output: ");
for name in names:
  print(f"{name} owes: Rs.{each_person_share}");
