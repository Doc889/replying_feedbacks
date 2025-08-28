import sqlite3


def creating_of_db():
    conn = sqlite3.connect("interaction_with_db/replies.db")

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS replies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) NOT NULL,
            reply TEXT NOT NULL
        )
        """)
    conn.commit()
