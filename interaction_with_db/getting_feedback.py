import sqlite3

feedback = ""


def get_the_feedback(): # Функция для выгрузки отзыва из базы данных
    global feedback
    conn = sqlite3.connect('interaction_with_db/replies.db')

    cur = conn.cursor()

    cur.execute("SELECT id, reply FROM replies")

    reply_information = cur.fetchone()
    user_id = reply_information[0]
    feedback = reply_information[1]

    if reply_information:
        cur.execute("DELETE FROM replies WHERE id = ?", (user_id,))
        conn.commit()
