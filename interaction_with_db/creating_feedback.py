import sqlite3

def creating_feedback(): # Временная функция для создания отзыва
    conn = sqlite3.connect('interaction_with_db/replies.db')

    cur = conn.cursor()

    username = str(input("Напишите свой username: "))
    reply = str(input("Напишите свой отзыв: "))

    cur.execute("INSERT INTO replies (username, reply) VALUES (?, ?)", (username, reply))

    conn.commit()

    cur.execute("SELECT * FROM replies")
    print(cur.fetchall())