import os
import time
from pathlib import Path
from datetime import datetime, timedelta

def clean_temp_files(
    temp_dir: str | Path,
    pattern: str = "*",
    max_age_hours: float = 24.0,
    dry_run: bool = False,
) -> list[Path]:
    """
    Delete temporary files older than ``max_age_hours`` from ``temp_dir``.

    Parameters
    ----------
    temp_dir : str | Path
        Directory where temporary files are stored.
    pattern : str, optional
        Glob pattern to match temporary files (default: "*").
    max_age_hours : float, optional
        Age threshold in hours. Files older than this will be removed.
    dry_run : bool, optional
        If True, the function will only print which files would be deleted
        without actually deleting them.

    Returns
    -------
    list[Path]
        Paths of files that were deleted (or would have been deleted in dry‑run).
    """
    temp_dir = Path(temp_dir).expanduser().resolve()
    if not temp_dir.is_dir():
        raise NotADirectoryError(f"{temp_dir} is not a directory")

    cutoff = datetime.now() - timedelta(hours=max_age_hours)
    removed_files = []

    for path in temp_dir.glob(pattern):
        if not path.is_file():
            continue  # skip directories or other non‑file objects

        try:
            mtime = datetime.fromtimestamp(path.stat().st_mtime)
        except OSError:
            continue  # skip files we can't stat

        if mtime < cutoff:
            if dry_run:
                print(f"[DRY RUN] Would delete: {path}")
            else:
                try:
                    path.unlink()
                    print(f"Deleted: {path}")
                except OSError as exc:
                    print(f"Error deleting {path}: {exc}")
                    continue
            removed_files.append(path)

    return removed_files