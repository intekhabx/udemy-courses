name = input("Enter your name: ").strip();
profession = input("Enter your profession: ").strip();
goal = input("Enter your goal: ").strip();
emoji = input("Enter your favourite emoji: ").strip();
website = input("Enter your website url: ").strip();

isEmoji = emoji if len(emoji) >= 1 else "";
isWebsite = website if len(website) >= 1 else ""


bios = [
    f"{isEmoji} {name} | {profession}\n🎯 {goal}\n{"🔗 " + isWebsite}",
    f"{name} — {profession} on a mission to {goal.lower()} {isEmoji}\n{isWebsite}",
    f"{isEmoji} {profession} | {name}\nDreaming big: {goal}\n{isWebsite}",
    f"{name} {isEmoji}\n{profession} | {goal}\n{"👉 " + isWebsite}",
]


print("\n");
for bio in bios:
  print(bio);
  print("\n");


save_as_txt = input("Do you want to save bio as txt (y/n): ").strip().lower();

if(save_as_txt == "y" or save_as_txt == "yes"):
  
  choise = int(input(f"Which one want to save (1 - {len(bios)}): ").strip());
  
  with open(f"{name}-bio.txt", "w") as file:
    file.write(bios[choise - 1]);
    print("Your bio has been saved successfully");
  
print("Thank you!");


