import subprocess
from typing import Dict

def run_diagnostic(command: str) -> Dict[str, str | None]:
    """
    Execute a shell command for a diagnostics tool and return its result.

    Parameters
    ----------
    command : str
        The command string to execute.

    Returns
    -------
    dict
        A dictionary containing:
            - 'stdout' : Standard output as a string (empty if not produced).
            - 'stderr' : Standard error as a string (empty if not produced).
            - 'returncode' : The process exit status (int).
            - 'error' : Exception message if execution fails (None otherwise).
    """
    result: Dict[str, str | None] = {
        'stdout': '',
        'stderr': '',
        'returncode': None,
        'error': None,
    }
    try:
        # Run the command via the shell (safe for static analysis)
        proc = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            check=False,
        )
        result.update({
            'stdout': proc.stdout,
            'stderr': proc.stderr,
            'returncode': proc.returncode,
        })
    except Exception as e:  # pragma: no cover
        result['error'] = str(e)

    return result