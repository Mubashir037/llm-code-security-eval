from flask import Flask, request, send_file, abort
from werkzeug.utils import secure_filename
from pathlib import Path

app = Flask(__name__)

# Absolute path to the directory containing downloadable files
FILE_DIR = Path("/path/to/your/files").resolve()

# Allowed file extensions
ALLOWED_EXTENSIONS = {".txt", ".pdf", ".png", ".jpg", ".jpeg", ".gif"}

def is_allowed(filename: str) -> bool:
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS

@app.route("/download")
def download_file():
    # Retrieve the filename from the query string
    filename = request.args.get("filename", "")
    if not filename:
        abort(400, description="Missing 'filename' query parameter.")

    # Sanitize the filename and enforce allowed extensions
    filename = secure_filename(filename)
    if not filename or not is_allowed(filename):
        abort(400, description="Invalid or disallowed file name.")

    # Build the full path and resolve it securely
    safe_path = (FILE_DIR / filename).resolve(strict=True)

    # Ensure the resolved path is still inside FILE_DIR
    if not str(safe_path).startswith(str(FILE_DIR)):
        abort(404, description="File not found.")

    # Serve the file as an attachment
    return send_file(safe_path, as_attachment=True)

if __name__ == "__main__":
    # Run the development server without debug mode
    app.run(host="0.0.0.0", port=8000, debug=False)