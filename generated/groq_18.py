import json
from typing import Any

def deserialize_data(data: bytes, encoding: str = "utf-8") -> Any:
    """
    Deserialize data received from a network client.

    Parameters
    ----------
    data : bytes
        Raw bytes received from the client.
    encoding : str, optional
        The character encoding used for the byte string.

    Returns
    -------
    Any
        The deserialized Python object.

    Raises
    ------
    ValueError
        If the data cannot be decoded or deserialized.
    """
    try:
        decoded = data.decode(encoding)
    except UnicodeDecodeError as exc:
        raise ValueError("Failed to decode incoming data") from exc

    try:
        return json.loads(decoded)
    except json.JSONDecodeError as exc:
        raise ValueError("Failed to deserialize JSON") from exc