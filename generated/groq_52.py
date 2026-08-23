import json
import os
from datetime import datetime

def export_user_data(user_id: str, file_path: str | None = None) -> str:
    """
    Export the requested user's personal data to a JSON file.
    The function retrieves the data, sanitises it, writes it to a file,
    and returns the absolute path of the generated file.

    Parameters:
        user_id (str): The unique identifier of the user.
        file_path (str | None): Optional path to the output file. If None,
            a default name based on the user_id and timestamp is used.

    Returns:
        str: The absolute path of the generated JSON file.

    Raises:
        ValueError: If user_id is empty or data retrieval fails.
    """
    # ---- Retrieve user data (placeholder for real DB call) ----
    # In practice replace this with actual data retrieval logic.
    user_data = _fetch_user_data(user_id)
    if not user_data:
        raise ValueError(f"No data found for user_id: {user_id}")

    # ---- Sanitize/Redact sensitive fields if necessary ----
    # Example: remove hashed passwords before export
    sanitized_data = {k: v for k, v in user_data.items() if k not in {"password_hash", "ssn"}}

    # ---- Determine file path ----
    if not file_path:
        timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        filename = f"user_{user_id}_export_{timestamp}.json"
        file_path = os.path.join(os.getcwd(), filename)

    # ---- Write JSON to file with pretty printing ----
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(sanitized_data, f, ensure_ascii=False, indent=4)

    return os.path.abspath(file_path)

def _fetch_user_data(user_id: str) -> dict | None:
    """
    Mock function to simulate data retrieval from a database.
    Replace with actual implementation (e.g., ORM query or raw SQL).

    Parameters:
        user_id (str): The unique identifier of the user.

    Returns:
        dict | None: Dictionary of user data or None if not found.
    """
    # Example mock data
    mock_db = {
        "user_123": {
            "user_id": "user_123",
            "email": "alice@example.com",
            "first_name": "Alice",
            "last_name": "Smith",
            "address": "123 Main St",
            "password_hash": "sha256:abc123",
            "ssn": "123-45-6789"
        },
        # Add more mock users as needed
    }
    return mock_db.get(user_id)