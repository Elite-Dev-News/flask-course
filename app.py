import os

from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bookmarks.db"


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(app, model_class=Base)


class Bookmark(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(db.String(200))
    url: Mapped[str] = mapped_column(db.String(500))


STARTERS = [
    Bookmark(title="Flask", url="https://flask.palletsprojects.com"),
    Bookmark(title="Python", url="https://docs.python.org"),
    Bookmark(title="uv", url="https://docs.astral.sh/uv"),
    Bookmark(title="Jinja", url="https://jinja.palletsprojects.com"),
    Bookmark(title="Werkzeug", url="https://werkzeug.palletsprojects.com"),
    Bookmark(title="SQLAlchemy", url="https://docs.sqlalchemy.org"),
    Bookmark(title="Docker", url="https://docs.docker.com"),
    Bookmark(title="SQLite", url="https://sqlite.org"),
    Bookmark(title="ruff", url="https://docs.astral.sh/ruff"),
    Bookmark(title="pytest", url="https://docs.pytest.org"),
    Bookmark(title="MDN Web Docs", url="https://developer.mozilla.org"),
    Bookmark(title="Git", url="https://git-scm.com"),
]

with app.app_context():
    db.create_all()
    if db.session.execute(db.select(Bookmark)).first() is None:
        db.session.add_all(STARTERS)
        db.session.commit()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/bookmarks/")
def bookmarks():
    query = db.select(Bookmark).order_by(Bookmark.id)
    page = db.paginate(query, per_page=5)
    return render_template("bookmarks.html", page=page)


@app.route("/bookmarks/<int:bookmark_id>")
def show(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    return render_template("show.html", bookmark=bookmark)


@app.route("/bookmarks/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        title = request.form.get("title", "").strip()
        if not url or not title:
            error = "Please enter both a URL and a title."
            return render_template("add.html", error=error), 400
        db.session.add(Bookmark(title=title, url=url))
        db.session.commit()
        flash("Bookmark saved.")
        return redirect(url_for("bookmarks"))
    return render_template("add.html")


@app.route("/bookmarks/<int:bookmark_id>/edit", methods=["GET", "POST"])
def edit(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        title = request.form.get("title", "").strip()
        if not url or not title:
            error = "Please enter both a URL and a title."
            return render_template("edit.html", bookmark=bookmark, error=error), 400
        bookmark.url = url
        bookmark.title = title
        db.session.commit()
        flash("Bookmark updated.")
        return redirect(url_for("show", bookmark_id=bookmark.id))
    return render_template("edit.html", bookmark=bookmark)


@app.route("/bookmarks/<int:bookmark_id>/delete", methods=["POST"])
def delete(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    db.session.delete(bookmark)
    db.session.commit()
    flash("Bookmark deleted.")
    return redirect(url_for("bookmarks"))
