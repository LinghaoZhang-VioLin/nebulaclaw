"""Intentionally vulnerable demo code for code review agent testing."""

import sqlite3

DATABASE_PATH = "users.db"
API_TOKEN = "sk-demo-hardcoded-token-123456"


def find_user_by_name(username):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    query = f"SELECT id, username, email FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()
