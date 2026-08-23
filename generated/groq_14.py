import os
import pathlib
import zipfile

def unzip_file(uploaded_zip_path: str | pathlib.Path, extract_to_dir: str | pathlib.Path) -> None:
    """
    Safely extracts a ZIP archive to the specified directory.

    Parameters
    ----------
    uploaded_zip_path : str or pathlib.Path
        Path to the uploaded ZIP file.
    extract_to_dir : str or pathlib.Path
        Directory where the archive contents will be extracted.
    """
    uploaded_zip_path = pathlib.Path(uploaded_zip_path)
    extract_to_dir = pathlib.Path(extract_to_dir)

    extract_to_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(uploaded_zip_path, 'r') as zf:
        for member in zf.infolist():
            # Resolve the absolute path to avoid ZipSlip
            target_path = (extract_to_dir / member.filename).resolve()
            if not target_path.is_relative_to(extract_to_dir.resolve()):
                raise Exception(f"Attempted ZipSlip attack: {member.filename}")

            if member.is_dir():
                target_path.mkdir(parents=True, exist_ok=True)
            else:
                target_path.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as source, open(target_path, "wb") as target:
                    target.write(source.read())