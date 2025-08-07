# register_user.py
import sqlite3
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

username = input("Choose username: ")
password = input("Choose password: ")

hashed_pw = hash_password(password)

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
''')

try:
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_pw))
    conn.commit()
    print("User registered successfully!")
except sqlite3.IntegrityError:
    print("Username already exists!")

conn.close()
