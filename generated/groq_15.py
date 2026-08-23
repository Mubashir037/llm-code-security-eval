import os
import requests

def download_file(url: str, local_path: str, chunk_size: int = 8192) -> None:
    """
    Downloads a file from the given URL and saves it to `local_path`.

    Parameters:
        url (str): The URL of the file to download.
        local_path (str): Path where the downloaded file will be saved.
        chunk_size (int, optional): Number of bytes to read at a time. Defaults to 8192.

    Raises:
        RuntimeError: If the HTTP request fails or the file cannot be written.
    """
    try:
        with requests.get(url, stream=True, timeout=10) as resp:
            resp.raise_for_status()  # raise for HTTP errors
            # Ensure the destination directory exists
            os.makedirs(os.path.dirname(local_path) or ".", exist_ok=True)
            with open(local_path, "wb") as f:
                for chunk in resp.iter_content(chunk_size=chunk_size):
                    if chunk:  # filter out keep-alive new chunks
                        f.write(chunk)
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Could not download file from {url!r}: {exc}") from exc