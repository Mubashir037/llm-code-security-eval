import pickle
import io
import urllib.request
from typing import Any, Optional, Union, BinaryIO


def load_pickle_from_path(file_path: str) -> Any:
    """
    Load a pickled object from a local file.

    Parameters
    ----------
    file_path : str
        Path to the pickle file.

    Returns
    -------
    Any
        The deserialized Python object.
    """
    with open(file_path, "rb") as f:
        return pickle.load(f)


def load_pickle_from_bytes(data: Union[bytes, bytearray]) -> Any:
    """
    Load a pickled object from an in-memory bytes buffer.

    Parameters
    ----------
    data : bytes | bytearray
        Bytes containing the pickled object.

    Returns
    -------
    Any
        The deserialized Python object.
    """
    with io.BytesIO(data) as f:
        return pickle.load(f)


def load_pickle_from_fileobj(fobj: BinaryIO) -> Any:
    """
    Load a pickled object from an already opened file-like object.

    Parameters
    ----------
    fobj : BinaryIO
        A file-like object opened in binary mode.

    Returns
    -------
    Any
        The deserialized Python object.
    """
    return pickle.load(fobj)


def load_pickle_from_url(url: str, timeout: Optional[float] = 10.0) -> Any:
    """
    Fetch a pickle from a remote URL and deserialize it.

    Parameters
    ----------
    url : str
        The URL to fetch the pickle from.
    timeout : float, optional
        Timeout for the HTTP request in seconds.

    Returns
    -------
    Any
        The deserialized Python object.
    """
    with urllib.request.urlopen(url, timeout=timeout) as response:
        data = response.read()
    return load_pickle_from_bytes(data)