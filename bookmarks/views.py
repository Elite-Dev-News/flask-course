from flask import Blueprint, flash, redirect, render_template, request, url_for

from bookmarks.extensions import db
from bookmarks.models import Bookmark

bp = Blueprint("bm", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/bookmarks/")
def bookmarks():
    query = db.select(Bookmark).order_by(Bookmark.id)
    page = db.paginate(query, per_page=5)
    return render_template("bookmarks.html", page=page)


@bp.route("/bookmarks/<int:bookmark_id>")
def show(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    return render_template("show.html", bookmark=bookmark)


@bp.route("/bookmarks/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        title = request.form.get("title", "").strip()
        notes = request.form.get("notes", "").strip()
        if not url or not title:
            error = "Please enter both a URL and a title."
            return render_template("add.html", error=error), 400
        db.session.add(Bookmark(title=title, url=url, notes=notes))
        db.session.commit()
        flash("Bookmark saved.")
        return redirect(url_for("bm.bookmarks"))
    return render_template("add.html")


@bp.route("/bookmarks/<int:bookmark_id>/edit", methods=["GET", "POST"])
def edit(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        title = request.form.get("title", "").strip()
        notes = request.form.get("notes", "").strip()
        if not url or not title:
            error = "Please enter both a URL and a title."
            return render_template("edit.html", bookmark=bookmark, error=error), 400
        bookmark.url = url
        bookmark.title = title
        bookmark.notes = notes
        db.session.commit()
        flash("Bookmark updated.")
        return redirect(url_for("bm.show", bookmark_id=bookmark.id))
    return render_template("edit.html", bookmark=bookmark)


@bp.route("/bookmarks/<int:bookmark_id>/delete", methods=["POST"])
def delete(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    db.session.delete(bookmark)
    db.session.commit()
    flash("Bookmark deleted.")
    return redirect(url_for("bm.bookmarks"))
