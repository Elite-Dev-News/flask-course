from flask import Flask, abort, render_template

app = Flask(__name__)

BOOKMARKS = [
    {"id": 1, "title": "Flask", "url": "https://flask.palletsprojects.com"},
    {"id": 2, "title": "Python", "url": "https://docs.python.org"},
    {"id": 3, "title": "uv", "url": "https://docs.astral.sh/uv"},
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/bookmarks/")
def bookmarks():
    return render_template("bookmarks.html", bookmarks=BOOKMARKS)


@app.route("/bookmarks/<int:bookmark_id>")
def show(bookmark_id):
    for bookmark in BOOKMARKS:
        if bookmark["id"] == bookmark_id:
            return render_template("show.html", bookmark=bookmark)
    abort(404)
