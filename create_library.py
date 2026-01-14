import sqlite3

books = [
    ("BNBC 2020", "BNBC", "BNBC_2020.pdf"),
    ("ACI 318", "ACI", "ACI_318.pdf")
]

conn = sqlite3.connect("database.db")
cur = conn.cursor()

for b in books:
    cur.execute(
        "INSERT INTO library (title, category, filename) VALUES (?, ?, ?)", b
    )

conn.commit()
conn.close()

print("Books added successfully!")
