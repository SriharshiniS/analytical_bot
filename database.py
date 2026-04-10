import sqlite3

def get_connection():
    return sqlite3.connect("analytics.db")

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY,
            product TEXT,
            revenue INTEGER
        )
    """)

    conn.commit()
    conn.close()

def insert_data():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("INSERT INTO sales (product, revenue) VALUES ('A', 1000)")
    cur.execute("INSERT INTO sales (product, revenue) VALUES ('B', 2000)")
    cur.execute("INSERT INTO sales (product, revenue) VALUES ('C', 3000)")

    conn.commit()
    conn.close()