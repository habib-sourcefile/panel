import sqlite3
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

email = "admin@projuktibid.com"
password = "admin123"

hashed = pwd_context.hash(password)

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT
)
""")

cur.execute(
    "INSERT OR IGNORE INTO users (email, password) VALUES (?, ?)",
    (email, hashed)
)

conn.commit()
conn.close()

print("✅ Admin user created")
