import secrets
import math

def generate_reset_token(length: int = 32) -> str:
    """
    Generate a cryptographically secure random token for password reset links.

    Parameters
    ----------
    length : int, optional
        Desired length of the token in characters (default is 32).

    Returns
    -------
    str
        A URL‑safe base64 encoded token of the specified length.
    """
    # Base64 encoding expands bytes to about 4/3 of their size.
    # Calculate the number of bytes needed to achieve the requested length.
    bytes_needed = math.ceil(length * 3 / 4)
    # Generate a random byte string and encode it in a URL‑safe base64 format.
    token = secrets.token_urlsafe(bytes_needed)
    # Trim the token to the exact requested length.
    return token[:length]