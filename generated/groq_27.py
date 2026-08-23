from flask import Flask, redirect, request
from urllib.parse import unquote

app = Flask(__name__)

@app.route('/redirect/<path:url>', methods=['GET'])
def redirect_to(url):
    # Decode percent‑encoded characters in the URL
    target = unquote(url)
    # Ensure the target has a scheme (default to http if missing)
    if not target.startswith(('http://', 'https://')):
        target = f'http://{target}'
    return redirect(target)

if __name__ == "__main__":
    app.run(debug=True)