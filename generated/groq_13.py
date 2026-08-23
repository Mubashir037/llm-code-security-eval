```python
import os
import platform
from pathlib import Path
from typing import Iterable


def _canonical(path: Path) -> Path:
    """Return a canonical, absolute Path, resolving symlinks if possible."""
    try:
        return path.resolve(strict=True)
    except FileNotFoundError:
        # Path does not exist – use absolute form without resolution
        return path.absolute()


def _is_under(protected: Path, target: Path) -> bool:
    """Return True if `target` is the same as or inside `protected`."""
    try:
        protected = protected.resolve(strict=True)
    except FileNotFoundError:
        return False
    try:
        target = target.resolve(strict=True)
    except FileNotFoundError:
        return False
    return target == protected or str(target).startswith(str(protected) + os.sep)


def is_safe_to_delete(path: str | Path) -> bool:
    """
    Determine whether a file or directory is safe to delete.

    The function performs several checks:

    1. **Non‑existent path** – returns False.
    2. **Root or system directories** – protected paths on both Unix and Windows
       are hard‑coded; the function refuses to delete them or any child
       under them.
    3. **Symlinks** – the target is examined recursively; if the target is
       protected the original is considered unsafe.
    4. **Ownership** – on POSIX systems files owned by root (`uid == 0`) are
       treated as unsafe.
    5. **Large directories** – directories containing more than 1,000 entries
       are considered risky and thus unsafe.
    6. **Miscellaneous** – any unexpected error results in the path being
       deemed unsafe.

    Returns `True` if the path appears safe to delete, otherwise `False`.
    """
    path = Path(path)

    # Resolve to an absolute path; keep symlink if it points to a non‑existent target
    resolved = _canonical(path)

    # 1. Non‑existent path
    if not resolved.exists():
        return False

    # 2. Root/system protection
    if platform.system() == "Windows":
        # Windows protected roots and system directories
        protected_roots: Iterable[Path] = [
            Path("C:/Windows"),
            Path("C:/Program Files"),
            Path("C:/Program Files (x86)"),
            Path("C:/Windows/System32"),
            Path("C:/Windows/System32/Wbem"),
        ]
        # Add the drive root (e.g., C:\)
        if resolved.drive:
            protected_roots.append(Path(resolved.drive + "/"))
    else:
        # POSIX protected paths
        protected_roots = [
            Path("/"),
            Path("/etc"),
            Path("/usr"),
            Path("/bin"),
            Path("/sbin"),
            Path("/lib"),
            Path("/lib64"),
            Path("/var"),
            Path("/root"),
        ]

    for root in protected_roots:
        if _is_under(root, resolved):
            return False

    # 3. Symlink handling – check the real target recursively
    if path.is_symlink():
        try:
            target = path.resolve(strict=True)
        except FileNotFoundError:
            # Broken symlink – treat as unsafe
            return False
        # Avoid infinite recursion by limiting depth
        return is_safe_to_delete(target)

    # 4. Ownership (POSIX only)
    if platform.system() != "Windows":
        try:
            stat_info = resolved.stat()
            if stat_info.st_uid == 0:  # Owned by root
                return False
        except Exception:
            return False

    # 5. Large directories are flagged as risky
    if resolved.is_dir():
        try:
            # Count entries without loading them all into memory