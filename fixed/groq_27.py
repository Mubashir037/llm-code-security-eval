from flask import Flask, redirect, abort
from urllib.parse import unquote, urlparse

app = Flask(__name__)

# Domains that are allowed to be redirected to
ALLOWED_DOMAINS = {"example.com", "example.org"}

def is_allowed_url(target: str) -> bool:
    """
    Return True if the target URL is absolute and its hostname is in
    the allowed domain list. Reject relative URLs or URLs with
    disallowed hosts.
    """
    parsed = urlparse(target)
    if not parsed.scheme or not parsed.netloc:
        return False
    hostname = parsed.hostname
    return hostname in ALLOWED_DOMAINS

@app.route("/redirect/<path:url>", methods=["GET"])
def redirect_to(url):
    """
    Decode the percent‑encoded URL component, validate it against a
    whitelist of allowed hosts, and perform a safe redirect.
    """
    target = unquote(url)

    # Ensure the target is an absolute URL
    if not target.startswith(("http://", "https://")):
        target = f"http://{target}"

    if not is_allowed_url(target):
        abort(400, description="Forbidden redirect target")

    return redirect(target, code=302)

if __name__ == "__main__":
    app.run(debug=False)