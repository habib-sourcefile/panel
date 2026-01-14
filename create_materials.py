import sqlite3
from datetime import datetime

materials = [
    ("Cement", "Bag", 0),
    ("Rod", "Kg", 0),
    ("Sand", "CFT", 0),
    ("Brick", "Piece", 0)
]

now = datetime.now().strftime("%Y-%m-%d %H:%M")

conn = sqlite3.connect("database.db")
cur = conn.cursor()

for m in materials:
    cur.execute(
        "INSERT INTO materials (name, unit, current_price, updated_at) VALUES (?, ?, ?, ?)",
        (m[0], m[1], m[2], now)
    )

conn.commit()
conn.close()

print("Materials added successfully!")
