import os

from flask import Flask

from bookmarks.extensions import db
from bookmarks.models import add_starters
from bookmarks.views import bp


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bookmarks.db"
    if test_config is not None:
        app.config.update(test_config)

    db.init_app(app)
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()
        add_starters()

    return app
