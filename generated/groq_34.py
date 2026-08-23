import hmac

def check_password(provided: str, stored: str) -> bool:
    """
    Compare two passwords securely.

    Parameters:
    - provided: The password supplied by the user.
    - stored:   The password stored in the system (plain text or hashed).

    Returns:
    - True if the passwords match, False otherwise.
    """
    # hmac.compare_digest performs a constant‑time comparison to mitigate timing attacks.
    return hmac.compare_digest(provided, stored)