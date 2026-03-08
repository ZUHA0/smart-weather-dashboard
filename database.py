import sqlite3

DATABASE = "favorites.db"


def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_favorite(city):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("INSERT INTO favorites (city) VALUES (?)", (city,))

    conn.commit()
    conn.close()


def get_favorites():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT city FROM favorites")

    favorites = cursor.fetchall()

    conn.close()

    return favorites