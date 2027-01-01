
from datetime import datetime
import time


# 1. Display Current Date and Time
def show_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# 2. Calculate Difference Between Two Dates
def find_difference(first_date, second_date):
    try:
        date_a = datetime.strptime(first_date, "%Y-%m-%d")
        date_b = datetime.strptime(second_date, "%Y-%m-%d")

        total_days = abs((date_b - date_a).days)

        return f"{total_days} days"

    except ValueError:
        return "Invalid date! Please use YYYY-MM-DD"


# 3. Format Date
def change_date_format(input_date):
    try:
        date_value = datetime.strptime(input_date, "%Y-%m-%d")
        return date_value.strftime("%d/%m/%Y")

    except ValueError:
        return "Invalid date! Please use YYYY-MM-DD"


# 4. Stopwatch
def start_stopwatch():
    input("Press Enter to START...")
    start_time = datetime.now()

    input("Press Enter to STOP...")
    end_time = datetime.now()

    elapsed_time = (end_time - start_time).total_seconds()

    print("Stopwatch Time:", round(elapsed_time, 2), "seconds")


# 5. Countdown Timer
def start_countdown(seconds):
    while seconds > 0:
        print("Time Remaining:", seconds, "seconds")
        time.sleep(1)
        seconds -= 1

    print("\nTime's up!")
