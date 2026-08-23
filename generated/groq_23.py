import bcrypt

def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt and return the hash as a UTF-8 string.
    
    Parameters
    ----------
    password : str
        The plaintext password to hash.
    
    Returns
    -------
    str
        The bcrypt hash of the password, suitable for storage.
    """
    # Ensure the password is in bytes
    password_bytes = password.encode("utf-8")
    
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    
    # Convert the hash to a string for storage
    return hashed_bytes.decode("utf-8")