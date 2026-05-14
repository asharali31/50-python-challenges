"""
Challenge 04: Minutes Alive Calculator

Write a Python script that calculates approximately how many minutes old a person is, based on their age in years.

Your program should:
1. Ask the user for their age in years (accept float values too).
2. Convert that age into:
   - Total days
   - Total hours
   - Total minutes
3. Display the result in a readable format.
"""

def calculate_minutes(age_years):
    DAYS_IN_YEAR = 365.25
    HOURS_IN_DAY = 24
    MINUTES_IN_HOUR = 60

    total_days = age_years * DAYS_IN_YEAR
    total_hours = total_days * HOURS_IN_DAY
    total_minutes = total_hours * MINUTES_IN_HOUR

    return round(total_days), round(total_hours), round(total_minutes)

while True:
    try:
        age = float(input("Enter your age in years: "))
        days, hours, minutes = calculate_minutes(age)

        print("\nYou are approx:")
        print(f"  -  {days} days old")
        print(f"  -  {hours} hours old")
        print(f"  -  {minutes} minutes old\n")
    
        again = input("Would you like to try again? (y/n): ")

        if again != 'y':
            print("Good bye!")
            break
    except:
        print("Please enter a valid number for age.") 