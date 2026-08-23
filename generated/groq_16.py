import tempfile
import os

def create_session_tempfile(prefix: str = "session_", suffix: str = ".tmp") -> str:
    """
    Create a temporary file for storing session data and return its file path.

    Parameters:
    - prefix (str): Optional prefix for the temporary file name.
    - suffix (str): Optional suffix for the temporary file name.

    Returns:
    - str: The absolute path to the temporary file.
    """
    # mkstemp returns a tuple (file descriptor, path). We close the descriptor
    # immediately because the caller will open the file as needed.
    fd, path = tempfile.mkstemp(prefix=prefix, suffix=suffix, text=True)
    os.close(fd)
    return path