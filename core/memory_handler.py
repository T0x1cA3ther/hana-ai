import sqlite3

conn = sqlite3.connect('memory.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS memory")

table_creation_query = '''
    CREATE TABLE memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        user_input TEXT NOT NULL,
        hana_response TEXT NOT NULL
    );
'''

cursor.execute(table_creation_query)
print("SQL Table Ready")

conn.close()