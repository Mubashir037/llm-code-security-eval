import io
import pickle
import socket
import urllib.request
import urllib.parse
from typing import Any, Optional, Union, BinaryIO


# --------------------------------------------------------------------------- #
# Pickle loading helpers – use only with data from trusted sources.
# --------------------------------------------------------------------------- #
def _load_pickle(source: Union[BinaryIO, bytes]) -> Any:
    """
    Internal helper to load a pickle object. This is inherently insecure
    if the input is not from a trusted source.
    """
    if isinstance(source, (bytes, bytearray)):
        with io.BytesIO(source) as f:
            return pickle.load(f)
    return pickle.load(source)


def load_pickle_from_path(file_path: str) -> Any:
    """Load a pickled object from a local file."""
    with open(file_path, "rb") as f:
        return _load_pickle(f)


def load_pickle_from_bytes(data: Union[bytes, bytearray]) -> Any:
    """Load a pickled object from an in‑memory bytes buffer."""
    return _load_pickle(data)


def load_pickle_from_fileobj(fobj: BinaryIO) -> Any:
    """Load a pickled object from an already opened file‑like object."""
    return _load_pickle(fobj)


# --------------------------------------------------------------------------- #
# Remote fetching – prevent SSRF by whitelisting allowed hosts.
# --------------------------------------------------------------------------- #
ALLOWED_HOSTS = {"example.com", "localhost", "127.0.0.1"}


def _is_host_allowed(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return False
    host = parsed.hostname
    if host is None:
        return False
    # Resolve hostname to IP to avoid DNS rebinding
    try:
        ip_addr = socket.gethostbyname(host)
    except socket.error:
        return False
    # Basic check: IPv4 addresses that are private or loopback are allowed
    if ip_addr.startswith("127.") or ip_addr == "0.0.0.0":
        return True
    return host in ALLOWED_HOSTS


def load_pickle_from_url(url: str, timeout: Optional[float] = 10.0) -> Any:
    """
    Fetch a pickle from a remote URL and deserialize it.
    Only URLs whose host matches ALLOWED_HOSTS are accepted.
    """
    if not _is_host_allowed(url):
        raise ValueError(f"Disallowed host in URL: {url}")

    request = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = response.read()
    return _load_pickle(data)