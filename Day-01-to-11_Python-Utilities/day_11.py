"""
Challenge 11: Friendship Compatibility Calculator

Build a Python script that calculates a fun "compatibility score" between two friends based on their names.

Your program should:
1. Ask for two names (friend A and friend B).
2. Count shared letters, vowels, and character positions to create a compatibility score (0-100).
3. Display the percentage with a themed message like:
   "You're like chai and samosa — made for each other!" or "Well... opposites attract, maybe?"
"""
   
def friendship_score(name1, name2):
    name1, name2 = name1.lower(), name2.lower()
    score = 0
    shared_letters = set(name1) & set(name2)
    vowels = set('aeiou')

    score += len(shared_letters) * 10
    score += len(vowels & shared_letters) * 10

    return min(score, 100)

def run_friendship_calculator():
    print("\n❤  Friendship Compatibility Calculator ❤\n")
    name1 = input("Enter first name: ")
    name2 = input("Enter second name: ")

    score = friendship_score(name1, name2)

    # print(f"\nScore: {score}")
    if score > 80:
        print("\nYou're like chai and samosa — made for each other!")
    elif score > 50:
        print("\nYou're kind of warm spacies!")
    else:
        print("\nMay be you're tea and your friend is coffee - you're not be jailous up together!")

run_friendship_calculator() 