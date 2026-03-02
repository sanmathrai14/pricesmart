import sqlite3

db = sqlite3.connect("pricesmart.db")

db.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    password TEXT,
    mobile TEXT
)
""")

db.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    product TEXT,
    time DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

db.execute("""
CREATE TABLE IF NOT EXISTS price_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    product TEXT,
    price INTEGER,
    time DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

db.commit()
db.close()

print("Database initialized")