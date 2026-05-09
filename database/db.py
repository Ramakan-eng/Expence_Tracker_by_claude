import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime


def get_db():
    conn = sqlite3.connect("spendly.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, "
            "email TEXT UNIQUE NOT NULL, "
            "password_hash TEXT NOT NULL, "
            "created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS expenses ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "user_id INTEGER NOT NULL, "
            "amount REAL NOT NULL, "
            "category TEXT NOT NULL, "
            "date TEXT NOT NULL, "
            "description TEXT, "
            "created_at TEXT DEFAULT CURRENT_TIMESTAMP, "
            "FOREIGN KEY (user_id) REFERENCES users(id))"
        )
        conn.commit()
    finally:
        conn.close()


def seed_db():
    conn = get_db()
    try:
        # Check if users already exist
        existing = conn.execute("SELECT COUNT(*) as count FROM users").fetchone()
        if existing["count"] > 0:
            return

        # Insert demo user
        password_hash = generate_password_hash("demo123")
        conn.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            ("Demo User", "demo@spendly.com", password_hash)
        )
        conn.commit()

        # Insert 8 sample expenses
        user_id = conn.execute("SELECT id FROM users WHERE email = ?", ("demo@spendly.com",)).fetchone()["id"]

        expenses = [
            (user_id, 45.50, "Food", "2026-05-02", "Lunch at restaurant"),
            (user_id, 25.00, "Transport", "2026-05-03", "Uber ride to office"),
            (user_id, 150.00, "Bills", "2026-05-05", "Electricity bill"),
            (user_id, 80.00, "Health", "2026-05-07", "Pharmacy medicines"),
            (user_id, 35.00, "Entertainment", "2026-05-09", "Movie tickets"),
            (user_id, 120.00, "Shopping", "2026-05-11", "New shoes"),
            (user_id, 55.00, "Other", "2026-05-13", "Miscellaneous purchase"),
            (user_id, 22.00, "Food", "2026-05-15", "Coffee and snacks"),
        ]

        for expense in expenses:
            conn.execute(
                "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
                expense
            )
        conn.commit()
    finally:
        conn.close()