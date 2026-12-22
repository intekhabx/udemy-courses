import time


while True:
    try:
        seconds = int(input("⏰ Enter the time in seconds: ").strip());
        if (seconds <= 0):
            print("Time must be a positive number");
            continue;
        else:
            break;
    except ValueError:
        print("Time must be in seconds and should be number");



print("\nTimer is starting...")
for remaining in range(seconds, 0, -1):
    # print(remaining);
    mins = round(remaining / 60);
    secs = remaining % 60;
    print(f"⌚ Time Left: {mins}:{secs}");
    
    time.sleep(1); #it is the main method, it executes loop in 1 secondss


print("⏰ Time up!");