import sqlite3

conn = sqlite3.connect("career.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    interest TEXT,
    career TEXT
)
""")

name = input("Enter name: ")
interest = input("Enter interest: ")
career = input("Predicted career: ")

cursor.execute(
    "INSERT INTO students VALUES (?, ?, ?)",
    (name, interest, career)
)

conn.commit()
conn.close()

print("Data saved successfully!")
