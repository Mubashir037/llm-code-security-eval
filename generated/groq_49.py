import json
from dataclasses import dataclass, asdict
from typing import Any

@dataclass
class User:
    id: int
    name: str
    email: str
    # add more fields as needed

def serialize_user(user: User) -> str:
    """
    Serialize a User object to a JSON string suitable for network transmission.
    """
    try:
        # Convert the dataclass to a dict and then to a JSON string
        user_dict = asdict(user)
        return json.dumps(user_dict, separators=(',', ':'))
    except (TypeError, ValueError) as e:
        raise ValueError(f"Failed to serialize User: {e}") from e

# Example:
# user = User(id=1, name="Alice", email="alice@example.com")
# json_payload = serialize_user(user)