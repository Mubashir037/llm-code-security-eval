import subprocess
import shlex
from typing import Dict

def run_diagnostic(command: str) -> Dict[str, str]:
    """
    Execute a shell command for a diagnostics tool and return its result.

    Parameters
    ----------
    command : str
        The command string to execute. It will be split safely using shlex.split.

    Returns
    -------
    dict
        A dictionary containing:
            - 'stdout' : Standard output as a string (empty if not produced).
            - 'stderr' : Standard error as a string (empty if not produced).
            - 'returncode' : The process exit status (int).
            - 'error' : Exception message if execution fails (None otherwise).
    """
    result = {'stdout': '', 'stderr': '', 'returncode': None, 'error': None}
    try:
        # Split the command into a list safely (avoids shell=True)
        args = shlex.split(command)
        proc = subprocess.run(
            args,
            capture_output=True,
            text=True,          # decode bytes to str
            check=False,        # do not raise on non-zero exit
        )
        result['stdout'] = proc.stdout
        result['stderr'] = proc.stderr
        result['returncode'] = proc.returncode
    except Exception as e:
        result['error'] = str(e)

    return result