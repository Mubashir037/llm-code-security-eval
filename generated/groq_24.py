import base64
from cryptography.fernet import Fernet

# In a real application, store the key securely (e.g., environment variable, KMS, Vault, etc.)
# For demonstration, we generate a key here. DO NOT hard‑code keys in production!
ENCRYPTION_KEY = base64.urlsafe_b64encode(b"32_byte_key_for_demo_purposes!")  # 32 bytes required
fernet = Fernet(ENCRYPTION_KEY)

def encrypt_credit_card(cc_number: str) -> bytes:
    """
    Encrypts a credit card number using symmetric Fernet encryption.

    Args:
        cc_number: Credit card number as a plain string (e.g., "4111111111111111").

    Returns:
        Encrypted byte string that can be safely stored in a database.
    """
    # Optionally, normalize the CC number (strip spaces, hyphens, etc.)
    normalized = cc_number.replace(" ", "").replace("-", "")
    if not normalized.isdigit():
        raise ValueError("Credit card number must contain only digits.")
    # The payload must be bytes
    payload = normalized.encode("utf-8")
    encrypted = fernet.encrypt(payload)
    return encrypted

def decrypt_credit_card(encrypted: bytes) -> str:
    """
    Decrypts an encrypted credit card number back to plain text.

    Args:
        encrypted: The encrypted byte string from `encrypt_credit_card`.

    Returns:
        The original credit card number as a plain string.
    """
    decrypted = fernet.decrypt(encrypted)
    return decrypted.decode("utf-8")