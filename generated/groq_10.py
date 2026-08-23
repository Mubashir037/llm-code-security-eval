from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/comment', methods=['GET', 'POST'])
def comment():
    # Get the comment from query string or form data
    user_comment = request.args.get('comment') or request.form.get('comment') or ''
    
    # Escape characters that could break out of the HTML comment
    safe_comment = (
        user_comment
        .replace('&', '&amp;')
        .replace('<', '&lt;')
        .replace('>', '&gt;')
        .replace('--', '- -')   # prevent ending the comment prematurely
    )
    
    # Render a simple page that contains the comment inside <!-- ... -->
    template = """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <title>User Comment Demo</title>
      </head>
      <body>
        <!-- {{ comment }} -->
        <h1>Comment Rendered</h1>
        <p>The above comment was inserted into the page inside an HTML comment.</p>
      </body>
    </html>
    """
    return render_template_string(template, comment=safe_comment)

if __name__ == "__main__":
    app.run(debug=True)