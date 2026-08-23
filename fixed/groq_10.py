from flask import Flask, request, render_template_string

app = Flask(__name__)
app.config['DEBUG'] = False

@app.route('/comment', methods=['GET', 'POST'])
def comment():
    # Retrieve comment from query string or form data
    user_comment = request.values.get('comment', '')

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
    return render_template_string(template, comment=user_comment)

if __name__ == "__main__":
    app.run()