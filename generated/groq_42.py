import time
from collections import defaultdict

# Configuration
MAX_ATTEMPTS = 5          # max allowed attempts in the window
WINDOW_SECONDS = 300      # window size in seconds (5 minutes)

# In‑memory store of attempt timestamps per user
_attempts = defaultdict(list)

def is_allowed(username: str) -> bool:
    """
    Returns True if the user is allowed to attempt login, otherwise False.
    Updates the attempt log with the current timestamp.
    """
    now = time.time()
    window_start = now - WINDOW_SECONDS

    # Remove timestamps outside the sliding window
    attempts = _attempts[username]
    while attempts and attempts[0] < window_start:
        attempts.pop(0)

    if len(attempts) >= MAX_ATTEMPTS:
        return False

    # Record the new attempt
    attempts.append(now)
    return True

# Example usage:
# if is_allowed(user):
#     # proceed with authentication
# else:
#     # block or throttle