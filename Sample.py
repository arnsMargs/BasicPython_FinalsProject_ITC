import time

print("===Countdown Timer===")

# Input validation
while True:
    try:
        seconds = int(input("Enter the time in seconds: "))
        if seconds < 0:
            print("Please try again. The number must be non-negative.")
        else:
            break
    except ValueError:
        print("Invalid input.")

print(f"\nCountdown starting from {seconds} seconds.")
print("Press Ctrl+C to stop the countdown.\n")

try:
    while seconds > 0:
        hours = seconds // 3600
        remaning_seconds = seconds % 3600
        mins = seconds // 60
        remaining_seconds = seconds % 60
        print(f"Time Remaining: {hours:02}:{mins:02}:{remaining_seconds:02}")
        time.sleep(1)
        seconds -= 1
    print("Time's up!!!")
except KeyboardInterrupt:
    print("\nCountdown stopped.")
    continue_count = input("Do you want to continue? (Y/N): ")
    if continue_count.lower() == 'y':
        print("Resuming countdown...")
        if remaining_seconds > 0:
            hours = remaining_seconds 
            mins = remaining_seconds
            seconds = remaining_seconds
            print(f"\nCountdown resuming from {hours:02}:{mins:02}:{seconds:02}")
            try:
                while seconds > 0:
                    hours = seconds // 3600
                    mins = seconds // 60
                    remaining_seconds = seconds % 60
                    print(f"Time Remaining: {hours:02}:{mins:02}:{remaining_seconds:02}")
                    time.sleep(1)
                    seconds -= 1
                print("Timesup!")
            except KeyboardInterrupt:
                print("\nCountdown stopped again.")
    else: 
        print("Countdown Terminated.")