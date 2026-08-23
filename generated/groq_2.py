import os
import hmac

# Stored admin key (e.g., from an environment variable or a secure config file)
ADMIN_KEY = os.getenv("ADMIN_API_KEY", "supersecret")

def is_valid_admin_key(api_key: str) -> bool:
    """
    Check if the provided API key matches the stored admin key.
    Uses constant‑time comparison to mitigate timing attacks.
    """
    return hmac.compare_digest(api_key, ADMIN_KEY)