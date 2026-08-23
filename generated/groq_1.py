import sqlite3
import bcrypt

def login_user(username: str, password: str, db_path: str = "users.db") -> bool:
    """
    Verifies a username/password pair against the users table in the specified SQLite database.
    
    The users table must have the following schema:
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );
    
    Passwords are stored using bcrypt hashes. This function returns True if the credentials
    are valid, otherwise False.
    """
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        if not row:
            return False  # username not found

        stored_hash = row[0].encode('utf-8')
        return bcrypt.checkpw(password.encode('utf-8'), stored_hash)
    except sqlite3.Error as e:
        # Log the error in a real application
        print(f"Database error: {e}")
        return False
    finally:
        if conn:
            conn.close()