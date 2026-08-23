import os
import json
import requests
from typing import Optional

def send_feedback(
    feedback_text: str,
    user_id: Optional[str] = None,
    webhook_url: Optional[str] = None,
    *,
    timeout: float = 5.0
) -> bool:
    """
    Send user‑submitted feedback to an internal Slack webhook.

    Parameters
    ----------
    feedback_text : str
        The content of the feedback message.
    user_id : Optional[str]
        Slack user ID or internal user identifier.  If provided, it will be
        included in the message.
    webhook_url : Optional[str]
        The Slack incoming webhook URL.  If not supplied, the function will
        look for the environment variable `SLACK_WEBHOOK_URL`.  Raises a
        ValueError if no URL is available.
    timeout : float, optional
        HTTP timeout in seconds.  Default is 5.0.

    Returns
    -------
    bool
        True if the message was posted successfully, False otherwise.

    Raises
    ------
    ValueError
        If the webhook URL is not provided or cannot be found.
    """
    # Resolve the webhook URL
    url = webhook_url or os.getenv("SLACK_WEBHOOK_URL")
    if not url:
        raise ValueError("Slack webhook URL not provided")

    # Build the message payload
    payload = {
        "text": f"*Feedback received*{f' from <@{user_id}>' if user_id else ''}:\n{feedback_text}",
        "mrkdwn": True,
    }

    # Send the request
    try:
        response = requests.post(url, data=json.dumps(payload), timeout=timeout)
        response.raise_for_status()
        return True
    except requests.RequestException as exc:
        # Log the error if you have a logging system; otherwise just return False
        print(f"Failed to send feedback to Slack: {exc}")
        return False