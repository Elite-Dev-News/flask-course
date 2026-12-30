from flask import Blueprint, flash, redirect, render_template, url_for

from bookmarks.extensions import db
from bookmarks.forms import BookmarkForm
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
    form = BookmarkForm()
    if form.validate_on_submit():
        bookmark = Bookmark()
        form.populate_obj(bookmark)
        db.session.add(bookmark)
        db.session.commit()
        flash("Bookmark saved.")
        return redirect(url_for("bm.bookmarks"))
    return render_template("add.html", form=form)


@bp.route("/bookmarks/<int:bookmark_id>/edit", methods=["GET", "POST"])
def edit(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    form = BookmarkForm(obj=bookmark)
    if form.validate_on_submit():
        form.populate_obj(bookmark)
        db.session.commit()
        flash("Bookmark updated.")
        return redirect(url_for("bm.show", bookmark_id=bookmark.id))
    return render_template("edit.html", form=form)


@bp.route("/bookmarks/<int:bookmark_id>/delete", methods=["POST"])
def delete(bookmark_id):
    bookmark = db.get_or_404(Bookmark, bookmark_id)
    db.session.delete(bookmark)
    db.session.commit()
    flash("Bookmark deleted.")
    return redirect(url_for("bm.bookmarks"))
