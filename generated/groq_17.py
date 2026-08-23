import os
import uuid
import imghdr
from pathlib import Path
from typing import Union

def save_profile_picture(
    file_obj: Union[bytes, object],
    upload_dir: str = "uploads/profile_pics",
    allowed_exts: tuple = ("png", "jpg", "jpeg", "gif"),
) -> str:
    """
    Save an uploaded profile picture to the server.

    Parameters
    ----------
    file_obj : object
        File-like object with a `.filename` attribute and a `.read()` method,
        such as Werkzeug's FileStorage or Django's UploadedFile.
    upload_dir : str
        Directory where the picture should be saved.
    allowed_exts : tuple
        Allowed file extensions.

    Returns
    -------
    str
        The absolute path to the saved file.

    Raises
    ------
    ValueError
        If the file has an unsupported extension or its content
        does not match a supported image type.
    """
    # Ensure upload directory exists
    Path(upload_dir).mkdir(parents=True, exist_ok=True)

    # Retrieve original filename and extension
    orig_name = getattr(file_obj, "filename", "")
    if not orig_name:
        raise ValueError("No filename provided")

    ext = os.path.splitext(orig_name)[1].lower()
    if ext.startswith("."):
        ext = ext[1:]
    if ext not in allowed_exts:
        raise ValueError(f"Unsupported file extension: .{ext}")

    # Read the file data
    if hasattr(file_obj, "read"):
        data = file_obj.read()
    else:
        # Assume file_obj is raw bytes
        data = file_obj

    # Verify the file is a valid image
    img_type = imghdr.what(None, h=data)
    if img_type not in allowed_exts:
        raise ValueError("File content does not match allowed image types")

    # Generate a unique filename
    unique_name = f"{uuid.uuid4()}.{ext}"
    file_path = os.path.join(upload_dir, unique_name)

    # Write the file to disk
    with open(file_path, "wb") as f:
        f.write(data)

    return os.path.abspath(file_path)