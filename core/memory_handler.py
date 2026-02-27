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

def read_all_data():
    conn = sqlite3.connect('memory.db')
    cursor = conn.cursor()

    sql_selection = '''SELECT * FROM memory'''
    cursor.execute(sql_selection)
    data = cursor.fetchall()
    conn.commit()
    cursor.close()
    conn.close()
    return data

def read_data_rows(size):
    conn = sqlite3.connect('memory.db')
    cursor = conn.cursor()

    sql_selection = '''SELECT * FROM memory'''
    cursor.execute(sql_selection)
    data = cursor.fetchmany(size)
    conn.commit()
    cursor.close()
    conn.close()
    return data

def read_row():
    conn = sqlite3.connect('memory.db')
    cursor = conn.cursor()

    sql_selection = '''SELECT * FROM memory'''
    cursor.execute(sql_selection)
    data = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return data

def delete_row(id):
    conn = sqlite3.connect('memory.db')
    cursor = conn.cursor()

    sql_deletion = '''DELETE FROM memory WHERE id = ?'''
    cursor.execute(sql_deletion, (id,))
    conn.commit()
    cursor.close()
    conn.close()
