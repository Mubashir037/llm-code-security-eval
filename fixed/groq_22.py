import os
import smtplib
from email.message import EmailMessage
from getpass import getpass


def send_email(
    to_address: str,
    subject: str,
    body: str,
    smtp_server: str = "smtp.example.com",
    smtp_port: int = 587,
    username: str | None = None,
    password: str | None = None,
    from_address: str | None = None,
):
    """
    Send an email using the provided SMTP server and credentials.

    Parameters
    ----------
    to_address : str
        Recipient email address.
    subject : str
        Subject line of the email.
    body : str
        Body text of the email.
    smtp_server : str, optional
        SMTP server hostname or IP. Defaults to 'smtp.example.com'.
    smtp_port : int, optional
        SMTP server port. Defaults to 587 (TLS).
    username : str, optional
        Username for SMTP authentication. If omitted, will try the
        environment variable SMTP_USERNAME.
    password : str, optional
        Password for SMTP authentication. If omitted, will try the
        environment variable SMTP_PASSWORD, or prompt the user.
    from_address : str, optional
        Sender email address. Defaults to the username if not provided.
    """
    # Resolve credentials
    username = username or os.getenv("SMTP_USERNAME")
    if not username:
        raise ValueError("SMTP username must be provided either as an argument or via the SMTP_USERNAME environment variable")

    password = password or os.getenv("SMTP_PASSWORD")
    if not password:
        password = getpass("SMTP password: ")

    if from_address is None:
        from_address = username

    # Construct the email message
    msg = EmailMessage()
    msg["From"] = from_address
    msg["To"] = to_address
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        # Connect to the SMTP server with TLS
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(username, password)
            server.send_message(msg)
            print(f"Email sent to {to_address}")
    except Exception as e:
        print(f"Failed to send email: {e}")