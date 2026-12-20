import os

from flask import Flask, abort, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")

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


@app.route("/bookmarks/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        title = request.form.get("title", "").strip()
        if not url or not title:
            error = "Please enter both a URL and a title."
            return render_template("add.html", error=error), 400
        BOOKMARKS.append({"id": len(BOOKMARKS) + 1, "title": title, "url": url})
        flash("Bookmark saved.")
        return redirect(url_for("bookmarks"))
    return render_template("add.html")
