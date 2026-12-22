names = ["Hitesh", "Ali", "Sam", "Rohan"];
bills = [50, 70, 100, 55];

for name, bill in zip(names, bills):
    print(f"{name} paid ${bill}");
