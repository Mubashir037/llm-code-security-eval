import secrets
from urllib.parse import urlencode

def generate_password_reset_link(
    user_id: str,
    base_url: str = "https://example.com/reset-password",
    token_length: int = 32,
) -> str:
    """
    Generate a secure, one‑time password reset link for a user.

    Parameters
    ----------
    user_id : str
        Unique identifier for the user (e.g., email or UUID).
    base_url : str, optional
        The endpoint that will handle the reset request. Must accept a
        "token" query parameter.
    token_length : int, optional
        Length of the randomly generated token in bytes.

    Returns
    -------
    str
        A fully‑qualified URL that the user can click to reset their password.
    """
    # 1. Create a cryptographically secure random token
    token = secrets.token_urlsafe(token_length)

    # 2. Store the token somewhere persistent (e.g., database, cache) along
    #    with an expiration timestamp if you want to limit its validity.
    #    This step is intentionally omitted because the function only
    #    returns the link.  In production, you would insert something like:
    #        db.save_reset_token(user_id, token, expires_at=now + timedelta(hours=1))
    #
    # 3. Build the link with the token as a query parameter
    params = {"token": token, "uid": user_id}
    link = f"{base_url}?{urlencode(params)}"

    return link