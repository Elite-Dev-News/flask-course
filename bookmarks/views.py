from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from bookmarks.extensions import db
from bookmarks.forms import BookmarkForm
from bookmarks.models import Bookmark

bp = Blueprint("bm", __name__)


def get_own_or_404(bookmark_id):
    mine = db.select(Bookmark).filter_by(owner_id=current_user.id)
    return db.one_or_404(mine.filter_by(id=bookmark_id))


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/bookmarks/")
@login_required
def bookmarks():
    query = db.select(Bookmark).filter_by(owner_id=current_user.id)
    page = db.paginate(query.order_by(Bookmark.id), per_page=5)
    return render_template("bookmarks.html", page=page)


@bp.route("/bookmarks/<int:bookmark_id>")
@login_required
def show(bookmark_id):
    bookmark = get_own_or_404(bookmark_id)
    return render_template("show.html", bookmark=bookmark)


@bp.route("/bookmarks/add", methods=["GET", "POST"])
@login_required
def add():
    form = BookmarkForm()
    if form.validate_on_submit():
        bookmark = Bookmark(owner_id=current_user.id)
        form.populate_obj(bookmark)
        db.session.add(bookmark)
        db.session.commit()
        flash("Bookmark saved.")
        return redirect(url_for("bm.bookmarks"))
    return render_template("add.html", form=form)


@bp.route("/bookmarks/<int:bookmark_id>/edit", methods=["GET", "POST"])
@login_required
def edit(bookmark_id):
    bookmark = get_own_or_404(bookmark_id)
    form = BookmarkForm(obj=bookmark)
    if form.validate_on_submit():
        form.populate_obj(bookmark)
        db.session.commit()
        flash("Bookmark updated.")
        return redirect(url_for("bm.show", bookmark_id=bookmark.id))
    return render_template("edit.html", form=form)


@bp.route("/bookmarks/<int:bookmark_id>/delete", methods=["POST"])
@login_required
def delete(bookmark_id):
    bookmark = get_own_or_404(bookmark_id)
    db.session.delete(bookmark)
    db.session.commit()
    flash("Bookmark deleted.")
    return redirect(url_for("bm.bookmarks"))
