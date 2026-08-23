import os
from pathlib import Path

def is_allowed_file(file_path: str, allowed_extensions=None) -> bool:
    """
    Check if a file's extension is in the allowed list.
    
    Parameters
    ----------
    file_path : str
        Path or filename of the file to check.
    allowed_extensions : set or list, optional
        A collection of allowed extensions (without leading dot, case‑insensitive).
        Defaults to a common set of safe extensions.
    
    Returns
    -------
    bool
        True if the file's extension is allowed, False otherwise.
    """
    if allowed_extensions is None:
        allowed_extensions = {"jpg", "jpeg", "png", "gif", "pdf", "txt", "csv", "xlsx", "docx"}
    
    # Normalize the extension: lowercase and strip leading dot
    ext = Path(file_path).suffix.lower().lstrip(".")
    return ext in allowed_extensions

# Example usage (uncomment to use in an upload handler):
# if not is_allowed_file(uploaded_file.filename):
#     raise ValueError("File type not allowed.")