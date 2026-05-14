"""
Challenge 06: Daily Learning Journal Logger

Build a Python script that allows you to maintain a daily learning journal. Each entry will be saved into a '.txt' file along with a timestamp.

Your program should:
1. Ask the user what they learned today.
2. Add the entry to a file called 'learning_journal.txt'.
3. Each entry should include the date and time it was written.
4. The journal should **append** new entries rather than overwrite.
"""

import datetime

entry = input("What did you learn today? ").strip()
rating = input("⭐ rate your productivity today (1-5, optional): ").strip()

now = datetime.datetime.now()
date_str = now.strftime("%Y-%m-%d - %I:%M:%p")

journal_entry = f"\n📅 {date_str}\n{entry}"

if rating:
    journal_entry += f"\nProductivity Rating: {rating}\n"
journal_entry += "\n" + "-" * 50 + "\n"

with open("learning_journal.txt", "a", encoding="utf-8") as f:
    f.write(journal_entry)

print("\nYour journal entry has been saved to 'learning_journal.txt' file") 