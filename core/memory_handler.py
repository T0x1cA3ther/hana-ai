import sqlite3

conn = sqlite3.connect('memory.db')
cursor = conn.cursor()

table_creation_query = '''
    CREATE TABLE IF NOT EXISTS memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        user_input TEXT NOT NULL,
        hana_response TEXT NOT NULL
    );
'''

cursor.execute(table_creation_query)
print("SQL Table Ready")

cursor.close()
conn.close()

#Functions below
def insert_data(timestamp, user_input, response):
    conn = sqlite3.connect('memory.db')
    cursor = conn.cursor()

    sql_insertion = '''INSERT INTO memory (timestamp, user_input, hana_response) VALUES (?, ?, ?)'''
    data = (timestamp, user_input, response)
    cursor.execute(sql_insertion, data)
    conn.commit()
    cursor.close()
    conn.close()