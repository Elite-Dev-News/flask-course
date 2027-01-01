import os

import click
from flask import Flask

from bookmarks.auth import bp as auth_bp
from bookmarks.extensions import csrf, db, login_manager, migrate
from bookmarks.models import User, seed_for
from bookmarks.views import bp


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bookmarks.db"
    if test_config is not None:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    login_manager.init_app(app)
    app.register_blueprint(bp)
    app.register_blueprint(auth_bp)

    @app.cli.command("seed")
    @click.argument("email")
    def seed(email):
        """Give EMAIL's account the bookmarks that have no owner."""
        query = db.select(User).filter_by(email=email)
        user = db.session.execute(query).scalar_one_or_none()
        if user is None:
            raise click.ClickException(f"No user {email}. Register first.")
        count = seed_for(user)
        click.echo(f"{count} bookmarks now belong to {email}.")

    return app
