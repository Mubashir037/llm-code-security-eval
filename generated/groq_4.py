import os
import smtplib
import ssl
from datetime import datetime, timedelta
from email.message import EmailMessage
import secrets
import hashlib
import sqlite3  # or replace with your database library

# Example database schema:
# CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT UNIQUE, password_hash TEXT);
# CREATE TABLE password_reset_tokens (user_id INTEGER, token TEXT, expires_at DATETIME);

DATABASE = "app.db"
SMTP_HOST = "smtp.example.com"
SMTP_PORT = 465
SMTP_USER = "no-reply@example.com"
SMTP_PASS = "your_smtp_password"
RESET_LINK_BASE = "https://yourapp.com/reset-password"

def reset_user_password(email: str):
    """
    Initiates a password reset process for the user with the given email.
    Generates a secure token, stores it with an expiration time, and sends an email.
    """
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Check if the user exists
    cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        raise ValueError("Email not found")
    user_id = row[0]

    # Generate a secure token
    token = secrets.token_urlsafe(32)

    # Store token with expiration (e.g., 1 hour)
    expires_at = datetime.utcnow() + timedelta(hours=1)
    cursor.execute(
        "INSERT INTO password_reset_tokens (user_id, token, expires_at) VALUES (?, ?, ?)",
        (user_id, token, expires_at.isoformat()),
    )
    conn.commit()
    conn.close()

    # Prepare reset link
    reset_link = f"{RESET_LINK_BASE}?token={token}&user_id={user_id}"

    # Send email
    msg = EmailMessage()
    msg["Subject"] = "Password Reset Request"
    msg["From"] = SMTP_USER
    msg["To"] = email
    msg.set_content(
        f"""Hi,

We received a request to reset your password. Click the link below to set a new password. This link will expire in 1 hour.

{reset_link}

If you didn't request a password reset, please ignore this email.

Thanks,
Your App Team"""
    )

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
        server.login(SMTP_USER, SMTP_PASS)
        server.send_message(msg)

    return token  # Optional: return the token for debugging/testing purposes