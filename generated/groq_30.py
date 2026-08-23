import requests

def proxy_request(method: str, path: str, *, data=None, json=None, headers=None, timeout: int = 10):
    """
    Proxy an HTTP request to an internal service.

    Parameters:
        method (str): HTTP method (GET, POST, PUT, DELETE, etc.).
        path (str): The relative path on the internal service (e.g., "/api/v1/resource").
        data: Raw data to send in the request body.
        json: A JSON-serializable Python object to send as JSON.
        headers (dict): Optional request headers to forward.
        timeout (int): Timeout in seconds for the internal request.

    Returns:
        requests.Response: The response object received from the internal service.

    Raises:
        requests.RequestException: If the request fails.
    """
    # Base URL of the internal service (adjust as needed)
    INTERNAL_SERVICE_BASE = "http://internal-service.internal"

    url = f"{INTERNAL_SERVICE_BASE.rstrip('/')}/{path.lstrip('/')}"
    try:
        response = requests.request(
            method=method.upper(),
            url=url,
            headers=headers,
            data=data,
            json=json,
            timeout=timeout
        )
        response.raise_for_status()
    except requests.RequestException as e:
        # Log or handle the error as appropriate
        raise e

    return response