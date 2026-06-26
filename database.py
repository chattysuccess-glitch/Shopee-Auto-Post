import sqlite3

DB = "data/posted.db"


def connect():
    return sqlite3.connect(DB)


def create_database():

    conn = connect()

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS posted(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id TEXT UNIQUE,
            product_name TEXT,
            affiliate_link TEXT,
            post_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def is_posted(product_id):

    conn = connect()

    cur = conn.cursor()

    cur.execute(
        "SELECT product_id FROM posted WHERE product_id=?",
        (product_id,)
    )

    data = cur.fetchone()

    conn.close()

    return data is not None


def save_post(product_id, name, link):

    conn = connect()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT OR IGNORE INTO posted
        (product_id,product_name,affiliate_link)
        VALUES(?,?,?)
        """,
        (
            product_id,
            name,
            link
        )
    )

    conn.commit()

    conn.close()