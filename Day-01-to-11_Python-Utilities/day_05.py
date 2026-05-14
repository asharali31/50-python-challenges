"""
Challenge 05: Emoji Enhancer for Messages

Create a Python script that takes a message and adds emojis after specific keywords to make it more expressive.

Your program should:
1. Ask the user to input a message.
2. Add emojis after certain keywords (like "happy", "love", "code", "tea", etc.).
3. Print the updated message with emojis.
"""

emoji_map_fun = {
    "love": "❤",
    "happy": "😊",
    "code": "💻",
    "tea": "☕",
    "music": "🎵",
    "food": "🍕"
}

message = input("Enter your message: ")

updated_words = []

for word in message.split():
    cleaned = word.lower().strip(".,!?")
    emoji = emoji_map_fun.get(cleaned, "")
    if emoji:
        updated_words.append(f"{word} {emoji} ")
    else:
        updated_words.append(word)

updated_message = " ".join(updated_words)
print(f"\nEnhanced Message: {updated_message}")  