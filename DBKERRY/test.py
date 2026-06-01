import sqlite3

conn = sqlite3.connect('kerry.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT
    )
""")

cursor.execute("""
    INSERT INTO clientes (nombre, telefono) 
    VALUES ('Kerry', '123-4567890')
""")


conn.commit()
conn.close()