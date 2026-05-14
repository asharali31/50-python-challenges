"""
Challenge 10: Building a Caesar Cipher (Secret Message Encryptor & Decryptor)

Create a Python script that helps you send secret messages to your friend using simple encryption.

Your program should:
1. Ask the user if they want to (E)ncrypt or (D)ecrypt a message.
2. If encrypting:
   - Ask for a message and a numeric secret key.
   - Use a Caesar Cipher (shift letters by the key value).
   - Output the encrypted message.
3. If decrypting:
   - Ask for the encrypted message and key.
   - Reverse the encryption to get the original message.

Rules:
- Only encrypt letters; leave spaces and punctuation as-is.
- Make sure the letters wrap around (e.g., 'z' + 1 → 'a').
"""

def encrypt(message, key):
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + key) % 26 + base
            result += chr(shifted)
        else:
            result += char
    return result

def decrypt(message, key):
    return encrypt(message, -key)

print("\n\bSecret Message Program\b")
choice = input("\nDo you want to E or D? ").strip().lower()

if choice == "e":
    text = input("\nEnter your message: ")
    try:
        key = int(input("Enter a number b/w 1 and 25: "))
        encrypted = encrypt(text, key)
        print(f"\nEncrypted Message: {encrypted}\n")
    except ValueError:
        print("\nInvalid key")

elif choice == "d":
    text = input("\nEnter your encrypted message: ")
    try:
        key = int(input("Enter a number b/w 1 and 25: "))
        decrypted = decrypt(text, key)
        print(f"\nDecrypted Message: {decrypted}\n")
    except ValueError:
        print("\nInvalid key")

else:
    print("\nInvalid choice") 
    