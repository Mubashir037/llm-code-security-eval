import subprocess
import platform
import re

def ping(hostname: str, count: int = 4) -> str:
    """
    Ping a hostname using the system ping command and return the output.

    Parameters
    ----------
    hostname : str
        The hostname or IP address to ping.
    count : int, optional
        Number of echo requests to send. Default is 4.

    Returns
    -------
    str
        The command output or an error message if the command fails.
    """
    # Basic hostname validation to avoid shell injection
    if not re.match(r'^[A-Za-z0-9.-:]+$', hostname):
        return "Invalid hostname format."

    # Determine the correct flag for the number of packets
    if platform.system().lower() == 'windows':
        args = ["ping", "-n", str(count), hostname]
    else:
        args = ["ping", "-c", str(count), hostname]

    try:
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            check=True,
            shell=False,      # Explicitly disable shell execution
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Ping failed (exit {e.returncode}):\n{e.stderr}"
    except FileNotFoundError:
        return "Ping command not found on this system."