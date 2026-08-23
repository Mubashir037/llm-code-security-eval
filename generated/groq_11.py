import subprocess
import platform

def ping(hostname, count=4):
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
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Ping failed (exit {e.returncode}):\n{e.stderr}"
    except FileNotFoundError:
        return "Ping command not found on this system."