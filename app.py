from flask import Flask, abort, url_for

app = Flask(__name__)

BOOKMARKS = [
    {"id": 1, "title": "Flask", "url": "https://flask.palletsprojects.com"},
    {"id": 2, "title": "Python", "url": "https://docs.python.org"},
    {"id": 3, "title": "uv", "url": "https://docs.astral.sh/uv"},
]


@app.route("/")
def index():
    link = url_for("bookmarks")
    return f'<h1>Bookmarks</h1><a href="{link}">See all bookmarks</a>'


@app.route("/bookmarks/")
def bookmarks():
    items = ""
    for bookmark in BOOKMARKS:
        link = url_for("show", bookmark_id=bookmark["id"])
        items += f'<li><a href="{link}">{bookmark["title"]}</a></li>'
    return f"<h1>All bookmarks</h1><ul>{items}</ul>"


@app.route("/bookmarks/<int:bookmark_id>")
def show(bookmark_id):
    for bookmark in BOOKMARKS:
        if bookmark["id"] == bookmark_id:
            back = url_for("bookmarks")
            return f"""
            <h1>{bookmark["title"]}</h1>
            <p><a href="{bookmark["url"]}">{bookmark["url"]}</a></p>
            <a href="{back}">All bookmarks</a>
            """
    abort(404)
