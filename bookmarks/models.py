from sqlalchemy.orm import Mapped, mapped_column

from bookmarks.extensions import db


class Bookmark(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(db.String(200))
    url: Mapped[str] = mapped_column(db.String(500))
    notes: Mapped[str | None] = mapped_column(db.Text)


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


def add_starters():
    if db.session.execute(db.select(Bookmark)).first() is None:
        for title, url in STARTERS:
            db.session.add(Bookmark(title=title, url=url))
        db.session.commit()
