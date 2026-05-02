import sqlite3
from langchain.tools import tool

def init_db():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER
    )
    """)

    cursor.execute("INSERT INTO products (name, price) VALUES ('iphone', 1000)")
    cursor.execute("INSERT INTO products (name, price) VALUES ('laptop', 1500)")

    conn.commit()
    conn.close()


@tool
def search_db(query: str) -> str:
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    cursor.execute(f"SELECT * FROM products WHERE name LIKE '%{query}%'")
    result = cursor.fetchall()

    conn.close()
    return str(result)