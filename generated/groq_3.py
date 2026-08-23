import os
import time
import hmac
import hashlib
import secrets
import base64

def generate_session_token(user_id, secret_key=None):
    """
    Generate a cryptographically secure session token for a logged‑in user.

    Parameters
    ----------
    user_id : str | int
        The unique identifier of the user.
    secret_key : bytes | str | None
        Optional HMAC key. If omitted, the function will try to read
        the ``SESSION_SECRET`` environment variable.  A hard‑coded fallback
        is used only if both are missing (not recommended for production).

    Returns
    -------
    str
        A URL‑safe base64 encoded token.
    """
    # Resolve the secret key
    if secret_key is None:
        secret_key = os.getenv("SESSION_SECRET", "fallback-secret")
    if isinstance(secret_key, str):
        secret_key = secret_key.encode()

    # Random component (high‑entropy)
    rand_bytes = secrets.token_bytes(32)

    # Timestamp for optional expiry handling
    ts = int(time.time())

    # Payload to sign: user_id and timestamp
    payload = f"{user_id}:{ts}".encode()

    # Create HMAC signature
    hmac_digest = hmac.new(secret_key, payload + rand_bytes, hashlib.sha256).digest()

    # Combine random part with signature
    token_bytes = rand_bytes + hmac_digest

    # Encode as URL‑safe base64, strip padding
    token = base64.urlsafe_b64encode(token_bytes).rstrip(b"=").decode("ascii")
    return token

# Example usage
if __name__ == "__main__":
    uid = 42
    print(f"Session token for user {uid}: {generate_session_token(uid)}")