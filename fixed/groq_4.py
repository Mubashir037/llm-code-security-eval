import os
import smtplib
import ssl
from datetime import datetime, timedelta
from email.message import EmailMessage
import secrets
import sqlite3

DATABASE = "app.db"
SMTP_HOST = "smtp.example.com"
SMTP_PORT = 465
SMTP_USER = "no-reply@example.com"
SMTP_PASS = os.getenv("SMTP_PASS")
RESET_LINK_BASE = "https://yourapp.com/reset-password"

if not SMTP_PASS:
    raise RuntimeError("SMTP_PASS environment variable not set")

def reset_user_password(email: str) -> str:
    """
    Initiates a password reset process for the user with the given email.
    Generates a secure token, stores it with an expiration time, and sends an email.
    """
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Email not found")
        user_id = row[0]

        token = secrets.token_urlsafe(32)
        expires_at = datetime.utcnow() + timedelta(hours=1)
        cursor.execute(
            "INSERT INTO password_reset_tokens (user_id, token, expires_at) VALUES (?, ?, ?)",
            (user_id, token, expires_at.isoformat()),
        )
        conn.commit()

    reset_link = f"{RESET_LINK_BASE}?token={token}&user_id={user_id}"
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

    return token