import sqlite3

conn = sqlite3.connect(r"C:\Users\ruben\vscode\GenAIPatterns\main.db")

cursor = conn.cursor()
rows = cursor.execute("select * from users;")

for row in rows:
    print(f"{row}\n")

# prepare a list of of records to be inserted
users = [
    ('{"name":"Ruben", "role":"admin"}',),
    ('{"name":"John", "role":"user"}',),
    ('{"name":"Jane", "role":"user"}',),
]

cursor.executemany("INSERT INTO users (data) VALUES (?);", users)

for row in cursor.execute("select * from users;"):
    print(f"{row}\n")
