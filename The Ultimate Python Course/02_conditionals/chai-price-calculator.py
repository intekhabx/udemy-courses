cup_size = input("Enter the cup size (small/medium/large): ").lower();

if cup_size == "small":
    print("$10");
elif cup_size == "medium":
    print("$15");
elif cup_size == "large":
    print("$20");
else:
    print("Unknown cup size");
