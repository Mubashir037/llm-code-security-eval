import smtplib
from email.message import EmailMessage

def send_email(
    to_address: str,
    subject: str,
    body: str,
    smtp_server: str = "smtp.example.com",
    smtp_port: int = 587,
    username: str = "your_username",
    password: str = "your_password",
    from_address: str = None,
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
        Username for SMTP authentication. Replace with actual credentials.
    password : str, optional
        Password for SMTP authentication. Replace with actual credentials.
    from_address : str, optional
        Sender email address. Defaults to the username if not provided.
    """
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