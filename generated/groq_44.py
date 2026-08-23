def validate_input_length(value: str, min_length: int = 1, max_length: int = 255) -> bool:
    """
    Validate that a string input meets the specified length constraints.

    Args:
        value: The user input string to validate.
        min_length: Minimum allowed length (inclusive).
        max_length: Maximum allowed length (inclusive).

    Returns:
        True if the input is valid, otherwise raises a ValueError.

    Raises:
        TypeError: If the provided value is not a string.
        ValueError: If the length of the string is outside the allowed range.
    """
    if not isinstance(value, str):
        raise TypeError("Input must be a string.")

    length = len(value)
    if not (min_length <= length <= max_length):
        raise ValueError(
            f"Input length must be between {min_length} and {max_length} characters "
            f"(got {length})."
        )

    return True