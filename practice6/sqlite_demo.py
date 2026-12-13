import sqlite3

with sqlite3.connect(":memory:") as db:
    cursor = db.cursor()
    cursor.execute("CREATE TABLE users (name TEXT NOT NULL)")
    cursor.executemany(
        "INSERT INTO users (name) VALUES (?)",
        [("Алиса",), ("О'Нил",)],
    )

    for username in ("Алиса", "Вера", "О'Нил"):
        cursor.execute("SELECT name FROM users WHERE name = ?", (username,))
        names = [name for (name,) in cursor.fetchall()]
        print(f"{username} -> {names}")
