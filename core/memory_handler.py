import sqlite3

conn = sqlite3.connect('memory.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        user_input TEXT NOT NULL,
        hana_response TEXT NOT NULL
    );
''')

print("SQL Table Ready")
conn.close()