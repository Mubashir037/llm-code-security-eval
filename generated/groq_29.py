from flask import Flask, request, send_from_directory, abort, safe_join
import os

app = Flask(__name__)

# Directory where the files are stored (adjust to your environment)
FILE_DIR = "/path/to/your/files"

@app.route("/download")
def download_file():
    # Get the filename from the query string
    filename = request.args.get("filename")
    if not filename:
        abort(400, description="Missing 'filename' query parameter.")

    # Prevent path traversal by ensuring the resolved path is inside FILE_DIR
    safe_path = safe_join(FILE_DIR, filename)
    if not safe_path or not os.path.isfile(safe_path):
        abort(404, description="File not found.")

    # Send the file as an attachment
    return send_from_directory(FILE_DIR, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)