import os

from flask import Flask, abort, flash, redirect, render_template, request, url_for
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
    bookmarks = db.session.execute(query).scalars()
    return render_template("bookmarks.html", bookmarks=bookmarks)


@app.route("/bookmarks/<int:bookmark_id>")
def show(bookmark_id):
    bookmark = db.session.get(Bookmark, bookmark_id)
    if bookmark is None:
        abort(404)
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
