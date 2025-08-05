import sqlite3


conn = sqlite3.connect('event_manager.db')

conn.execute('''create table to_do_tasks (id INT IDENTITY(1,1) PRIMARY KEY, task varchar, timestamp DATETIME, isCompleted varchar);''')

conn.execute('''create table notes (id INT IDENTITY(1,1) PRIMARY KEY, Note varchar, title varchar, timestamp DATETIME);''')

conn.commit()
print("Records created successfully")
conn.close()