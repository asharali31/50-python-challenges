"""
Challenge 01: Self-Intro Script Generator

Create a Python script that interacts with the user and generates a personalized self-introduction.

Your program should:
1. Ask the user for their name, age, city, profession, and favorite hobby.
2. Format this data into a warm, friendly paragraph of self-introduction.
3. Print the final paragraph in a clean and readable format.
"""

import datetime

name = input("What is your name? ").strip()
age = input("How old are you? ").strip()
city = input("In which city do you live? ").strip()
profession = input("What is your profession? ").strip()
hobby = input("What is your favorite hobby? ").strip()

intro_message = (
    f"My name is {name}. I'm {age} years old and live in {city}. "
    f"I work as a {profession} and I absolutely enjoy {hobby} in my free time. "
    f"Nice to meet you!\n"
)

current_date = datetime.date.today().isoformat()
intro_message += f"\nLogged on: {current_date}"

border = "*" * 80
final_output = f"{border}\n{intro_message}\n{border}"

print("\n" + final_output) 