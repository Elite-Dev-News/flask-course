from flask_login import UserMixin
from sqlalchemy.orm import Mapped, mapped_column
from werkzeug.security import check_password_hash, generate_password_hash

from bookmarks.extensions import db, login_manager


class User(UserMixin, db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(db.String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(db.String(256))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


class Bookmark(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(db.String(200))
    url: Mapped[str] = mapped_column(db.String(500))
    notes: Mapped[str | None] = mapped_column(db.Text)
    owner_id: Mapped[int | None] = mapped_column(db.ForeignKey("user.id"))


STARTERS = [
    ("Flask", "https://flask.palletsprojects.com"),
    ("Python", "https://docs.python.org"),
    ("uv", "https://docs.astral.sh/uv"),
    ("Jinja", "https://jinja.palletsprojects.com"),
    ("Werkzeug", "https://werkzeug.palletsprojects.com"),
    ("SQLAlchemy", "https://docs.sqlalchemy.org"),
    ("Docker", "https://docs.docker.com"),
    ("SQLite", "https://sqlite.org"),
    ("ruff", "https://docs.astral.sh/ruff"),
    ("pytest", "https://docs.pytest.org"),
    ("MDN Web Docs", "https://developer.mozilla.org"),
    ("Git", "https://git-scm.com"),
]


def seed_for(user):
    """Give the user every bookmark that has no owner yet.

    On an empty database, add the 12 starter bookmarks first.
    """
    if db.session.execute(db.select(Bookmark)).first() is None:
        for title, url in STARTERS:
            db.session.add(Bookmark(title=title, url=url))
    unowned = db.select(Bookmark).filter_by(owner_id=None)
    bookmarks = db.session.execute(unowned).scalars().all()
    for bookmark in bookmarks:
        bookmark.owner_id = user.id
    db.session.commit()
    return len(bookmarks)
