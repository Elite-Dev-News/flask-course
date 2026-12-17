from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Bookmarks</h1>
    <p>Save the links you want to read later.</p>
    """
