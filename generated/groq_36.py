import json
import hmac
import hashlib
import base64
from datetime import datetime, timedelta
from http.cookies import SimpleCookie

def _sign_data(data: str, secret: str) -> str:
    """Return a base64‑encoded HMAC signature."""
    digest = hmac.new(secret.encode(), data.encode(), hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).decode()

def _make_cookie_value(session_dict: dict, secret: str) -> str:
    """Serialize and sign session data."""
    json_data = json.dumps(session_dict, separators=(',', ':'), sort_keys=True)
    signature = _sign_data(json_data, secret)
    return f"{json_data}|{signature}"

def _verify_cookie_value(cookie_value: str, secret: str) -> dict | None:
    """Verify and deserialize session data. Return None if invalid."""
    try:
        json_data, signature = cookie_value.rsplit("|", 1)
        expected_sig = _sign_data(json_data, secret)
        if not hmac.compare_digest(signature, expected_sig):
            return None
        return json.loads(json_data)
    except Exception:
        return None

def store_session_cookie(
    session_dict: dict,
    secret_key: str,
    name: str = "session",
    max_age: int | None = 3600,
    secure: bool = True,
    httponly: bool = True,
    samesite: str | None = "Lax",
) -> SimpleCookie:
    """
    Create a cookie with signed JSON session data.

    Parameters
    ----------
    session_dict : dict
        Session information to store.
    secret_key : str
        Secret key used for signing the cookie.
    name : str, optional
        Cookie name (default: "session").
    max_age : int or None, optional
        Max age in seconds (default: 3600). If None, cookie will be a session cookie.
    secure : bool, optional
        Set cookie to be sent only over HTTPS (default: True).
    httponly : bool, optional
        Prevent JavaScript access (default: True).
    samesite : str or None, optional
        SameSite attribute value ('Lax', 'Strict', 'None') or None.

    Returns
    -------
    SimpleCookie
        Cookie object ready to be attached to a HTTP response.
    """
    cookie = SimpleCookie()
    cookie_value = _make_cookie_value(session_dict, secret_key)
    morsel = cookie[name]
    morsel.value = cookie_value
    if max_age is not None:
        expires = datetime.utcnow() + timedelta(seconds=max_age)
        morsel["expires"] = expires.strftime("%a, %d-%b-%Y %H:%M:%S GMT")
        morsel["max-age"] = str(max_age)
    morsel["path"] = "/"
    if secure:
        morsel["secure"] = True
    if httponly:
        morsel["httponly"] = True
    if samesite:
        morsel["samesite"] = samesite
    return cookie