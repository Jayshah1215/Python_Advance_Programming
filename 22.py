# Write a Python program to insert data into an SQLite3 database and fetch it.

import sqlite3
conn = sqlite3.connect("data.db")
cursor = conn.cursor()
cursor.execute("INSERT INTO info VALUES (1, 'Jay')")
conn.commit()
cursor.execute("SELECT * FROM info")
print(cursor.fetchall())
conn.close()
