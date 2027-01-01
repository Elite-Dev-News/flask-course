from urllib.parse import urlsplit

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user

from bookmarks.extensions import db
from bookmarks.forms import LoginForm, RegisterForm
from bookmarks.models import User

bp = Blueprint("auth", __name__)


def safe_next(target):
    """Follow ?next= only to a page on this site (no open redirect)."""
    target = target or ""
    parts = urlsplit(target)
    if parts.netloc or not target.startswith("/") or "\\" in target:
        return url_for("bm.bookmarks")
    return target


@bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        query = db.select(User).filter_by(email=form.email.data)
        if db.session.execute(query).first():
            form.email.errors.append("That email is already registered.")
        else:
            user = User(email=form.email.data)
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash("Welcome! Your account is ready.")
            return redirect(url_for("bm.bookmarks"))
    return render_template("register.html", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        query = db.select(User).filter_by(email=form.email.data)
        user = db.session.execute(query).scalar_one_or_none()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(safe_next(request.args.get("next")))
        flash("Wrong email or password.")
    return render_template("login.html", form=form)


@bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You are logged out.")
    return redirect(url_for("auth.login"))
