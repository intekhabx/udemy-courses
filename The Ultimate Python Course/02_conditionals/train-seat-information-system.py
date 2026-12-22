seat_type = input("Enter your seat type (sleeper/AC/general/luxury) :").lower();

# switch case == match case

match seat_type:
    case "sleeper":
        print("You can sleep in sleeper");
    case "ac":
        print("You have AC in your train box");
    case "general":
        print("This ticket is cheapest in this train");
    case "luxury":
        print("You have all the service availabe");
    case _:
        print("Invalid seat type");
