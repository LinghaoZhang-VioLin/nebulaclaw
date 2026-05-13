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


def update_user_email(user_id, email):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    sql = "UPDATE users SET email = '" + email + "' WHERE id = " + str(user_id)
    cursor.execute(sql)
    conn.commit()
    return True


def get_email_domain(user):
    return user[2].split('@')[1]
