# Write a Python program to create a database and a table using SQLite3. 

import sqlite3
conn = sqlite3.connect("data.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS info (id INTEGER, name TEXT)")
conn.commit()
conn.close()