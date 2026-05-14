"""
Challenge 10: Offline Notes Locker

Create a terminal-based app that allows users to save, view, and search personal notes securely in an encrypted file.

Your program should:
1. Let users add notes with title and content.
2. Automatically encrypt each note using Fernet (AES under the hood).
3. Store all encrypted notes in a single `.vault` file (JSON format).
4. Allow listing of titles and viewing/decrypting selected notes.
5. Support searching by title or keyword.
"""

import os
import json
from cryptography.fernet import Fernet
from datetime import datetime

VAULT_FILE = "notes_vault.json"
KEY_FILE = "vault.key"

def load_or_create_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return Fernet(key)

fernet = load_or_create_key()

def load_vault():
    if not os.path.exists(VAULT_FILE):
        return []
    
    with open(VAULT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_vault(data):
    with open(VAULT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def add_note():
    title = input("\nEnter note title: ").strip()
    content = input("Enter note content: ").strip()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    encrypted_content = fernet.encrypt(content.encode()).decode()
    
    data = load_vault()
    data.append({
        "title": title,
        "content": encrypted_content,
        "timestamp": timestamp
    })
    save_vault(data)
    print("\n✅ Note added successfully")

def list_notes():
    data = load_vault()
    if not data:
        print("\nNo notes yet")
        return
    
    for idx, note in enumerate(data, start=1):
        print(f"\n{idx}. {note['title']} (Created on: {note['timestamp']})")

def view_note():
    list_notes()
    try:
        index = int(input("\nEnter note number to view: ")) - 1
        data = load_vault()
        if 0 <= index <= len(data):
            encrypted = data[index]["content"]
            decrypted = fernet.decrypt(encrypted.encode()).decode()
            print(f"\n 📝 {data[index]['title']} - {data[index]['timestamp']} \n\n {decrypted}")
        else:
            print("\nInvalid note number") 
    except:
        print("\nPlease enter a valid number")

def search_notes():
    keyword = input("\nEnter keyword to search: ").strip().lower()
    data = load_vault()
    found = [note for note in data if keyword in note["title"].lower()]
    if not found:
        print("\nNo matching notes found")
    else:
        for note in found:
            print(f"\n{note['title']} (Created on: {note['timestamp']})")

def main():
    while True:
        print("\n🔐 Offline Notes Locker")
        print("1. Add Note")
        print("2. List Notes")
        print("3. View Note")
        print("4. Search Notes")
        print("5. Exit")
        
        choice = input("\nChoose an option: ").strip()
        
        match choice:
            case "1": add_note()
            case "2": list_notes()
            case "3": view_note()
            case "4": search_notes()
            case "5": break
            case _: print("\nInvalid choice")

if __name__ == "__main__":
    main() 