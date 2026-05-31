import os
import psycopg2
from dotenv import load_dotenv

load_dotenv(dotenv_path="../root/.env")


def get_connection():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=5432
    )
    return conn


def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS problems (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            solved INTEGER DEFAULT 0,
            notes TEXT DEFAULT ''
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
