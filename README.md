# Flask Full Course – Step by Step

The code for the Elite Dev News **Flask Full Course – Step by Step** series: one small app, "Bookmarks",
grown part by part from a single route to a tested, deployed Flask project. Each part has its own tag,
so you can check out exactly the code shown in that video.

Built with Python 3.12, [uv](https://docs.astral.sh/uv/) and Flask 3.1 (plus Flask-SQLAlchemy 3.1 from part 05,
Flask-Migrate 4.1 from part 08, Flask-WTF 1.3 from part 09 and Flask-Login 0.6 from part 10).

## Run it

```bash
uv sync
uv run flask --app bookmarks db upgrade
uv run flask --app bookmarks run --debug
```

Then open http://127.0.0.1:5000/ in your browser. `db upgrade` creates `instance/bookmarks.db` from the migrations. From
part 10 on, bookmarks belong to users: register at http://127.0.0.1:5000/register, then give your account the 12 starter
bookmarks with `uv run flask --app bookmarks seed you@example.com` (the email you registered). On the part 08 and 09 tags
`seed` takes no email and adds the starters for everyone. On the part 05 to 07 tags the app creates its tables on its own,
so you only need `uv sync` and the run command. Parts 01 to 06 keep everything in one `app.py`, so on those tags the
command is `uv run flask --app app run --debug`.

Part 02: same command, then open http://127.0.0.1:5000/bookmarks/ and http://127.0.0.1:5000/bookmarks/1.

Part 03: the HTML now lives in `templates/` (every page extends `base.html`) and the CSS in `static/style.css`.

Part 04: same command, then open http://127.0.0.1:5000/bookmarks/add and save a bookmark (it stays in memory until
you stop the server). Flash messages need a secret key: the app reads `SECRET_KEY` from the environment and falls
back to `"dev"` on your own machine. Make a real one with
`uv run python -c 'import secrets; print(secrets.token_hex())'` and set it as `SECRET_KEY` anywhere else.

Part 05: same command. Bookmarks now live in a SQLite database (Flask-SQLAlchemy 3.1 with SQLAlchemy 2 typed
models), so they survive a server restart. The first start creates `instance/bookmarks.db` and adds the three
starter bookmarks. To start over with an empty list, stop the server and delete `instance/bookmarks.db`.

Part 06: same command. Each bookmark page now has an Edit link (the form opens filled in with the saved values) and a
Delete button. Delete is a small POST form, not a link, so a link, an image or a prefetch on another page can't
delete anything. A missing bookmark such as http://127.0.0.1:5000/bookmarks/999 answers with a clean 404, and the list
shows 5 bookmarks per page with Previous and Next links (`?page=2`). The app now starts with 12 starter bookmarks: if you
still have the database from part 05, stop the server and delete `instance/bookmarks.db` to get them.

Part 07: the single `app.py` is now a package, and the command is `uv run flask --app bookmarks run --debug` (Flask
finds the `create_app()` function on its own). The app works exactly as in part 06; only the files changed:

```text
bookmarks/
  __init__.py     create_app(): config, db.init_app, register the blueprint, create tables + starters
  extensions.py   db = SQLAlchemy(...), created without an app
  models.py       the Bookmark model and the starter bookmarks
  views.py        the "bm" blueprint with all the routes
  templates/      the HTML templates (moved inside the package)
  static/         style.css (moved inside the package)
```

Nothing imports a global `app`, so there are no circular imports. Endpoint names now start with the blueprint name, so
links use `url_for('bm.index')`, `url_for('bm.bookmarks')`, `url_for('bm.show', bookmark_id=...)` and so on
(`uv run flask --app bookmarks routes` lists them all).

Part 08: every bookmark now has an optional note (a Notes box on the add and edit forms, shown on the bookmark page). The
database is changed with migrations (Flask-Migrate, which runs Alembic): `create_app()` no longer calls `db.create_all()`
or adds the starters, so the app never touches the database while it starts. New files:

```text
bookmarks/
  extensions.py   db = SQLAlchemy(...) and migrate = Migrate()
  __init__.py     create_app(): migrate.init_app(app, db) and the "seed" command
migrations/
  alembic.ini, env.py, script.py.mako, README   made by flask db init
  versions/31b02fb660b4_create_bookmark_table.py   the bookmark table as it was in part 07
  versions/bd6a8e811b47_add_notes.py   adds the notes column
```

When you change a model: `uv run flask --app bookmarks db migrate -m "what changed"`, read the new file in
`migrations/versions/`, then `uv run flask --app bookmarks db upgrade`. `db downgrade` undoes the last migration,
`db current` and `db history` show where your database is. If you still have a database from part 07, keep your
bookmarks with `uv run flask --app bookmarks db stamp 31b02fb660b4` (it already has that table) and then
`uv run flask --app bookmarks db upgrade`.

Part 09: the add and edit forms are now Flask-WTF forms, and every form is protected against cross-site request
forgery (CSRF). New and changed files:

```text
bookmarks/
  forms.py        BookmarkForm: url (required, must be a URL), title (required, max 200), notes (optional, max 1000)
  extensions.py   csrf = CSRFProtect()
  __init__.py     create_app(): csrf.init_app(app)
  views.py        add and edit use form.validate_on_submit(); edit fills the form with BookmarkForm(obj=bookmark)
  templates/      add.html and edit.html render {{ form.csrf_token }}, the fields and each field's errors;
                  show.html's Delete form gets a hidden csrf_token input
```

A bad value shows its error under the box (try `htmx.org` without `https://`: "Invalid URL.") and the form keeps what
you typed. A POST without a valid token, for example from a form on another website, is refused with
`400 Bad Request: The CSRF token is missing.` Any plain HTML form that posts to the app needs
`<input type="hidden" name="csrf_token" value="{{ csrf_token() }}">`. The token is signed with `SECRET_KEY`, so set a real
one anywhere other than your own machine. No database change in this part.

Part 10: every person gets their own private bookmark list. Users register with an email and a password, log in and
log out (Flask-Login), and every bookmark page needs a login. New and changed files:

```text
bookmarks/
  auth.py         the "auth" blueprint: /register, /login (follows ?next= only to pages on this site), /logout (POST)
  models.py       User (email, password_hash) with set_password/check_password, the user_loader, Bookmark.owner_id
  extensions.py   login_manager = LoginManager() with login_view "auth.login"; a naming convention for constraints
  __init__.py     create_app(): login_manager.init_app(app), the auth blueprint, "seed EMAIL"
  forms.py        LoginForm and RegisterForm (password at least 8 characters)
  views.py        @login_required on every bookmark page; every query is filtered by current_user
  templates/      login.html and register.html; base.html shows your email and a Log out button
migrations/
  versions/a26e916816da_add_users_and_owners.py   the user table and bookmark.owner_id
```

Passwords are never stored: `werkzeug.security.generate_password_hash` saves a salted scrypt hash
(`scrypt:32768:8:1$...`). Opening a bookmark page while logged out redirects to `/login?next=...`, and asking for
someone else's bookmark by its number (for example `/bookmarks/3` when it isn't yours) answers 404, for show, edit and
delete alike. If you see `Exception: Missing user_loader or request_loader.`, the `@login_manager.user_loader` function
is missing.

Upgrading a database from part 09: `uv run flask --app bookmarks db upgrade` adds the user table and an empty owner
column, so your old bookmarks have no owner and nobody sees them. Register, then run
`uv run flask --app bookmarks seed you@example.com`: it gives every bookmark without an owner to that account. The
owner column allows empty values on purpose (making it required would fail on the old rows, the same trap as in part 08).
The naming convention in `extensions.py` gives the new foreign key a name; without it Alembic's SQLite batch mode stops
with `ValueError: Constraint must have a name`.

Debug mode is for your own machine only. Never turn it on for a server other people can reach.

## Parts

| Part | Topic | Video | Code |
| --- | --- | --- | --- |
| 01 | Hello Flask | [video](https://youtu.be/ZDGvTaI3eOg) | [`part-01`](../../tree/part-01) |
| 02 | Routes and url_for | [video](https://youtu.be/i0r-wzaWBPE) | [`part-02`](../../tree/part-02) |
| 03 | Templates (Jinja) and static files | [video](https://youtu.be/vQoj1ZVPdog) | [`part-03`](../../tree/part-03) |
| 04 | Forms, POST, redirect after POST and flash messages | [video](https://youtu.be/FFc9yoN3xHo) | [`part-04`](../../tree/part-04) |
| 05 | Database with Flask-SQLAlchemy (SQLAlchemy 2) | [video](https://youtu.be/g5oYKCfG1Qc) | [`part-05`](../../tree/part-05) |
| 06 | Edit, delete, 404 and pagination | [video](https://youtu.be/1l0Gsj0GRco) | [`part-06`](../../tree/part-06) |
| 07 | App factory and blueprints | [video](https://youtu.be/W5831-CLpHI) | [`part-07`](../../tree/part-07) |
| 08 | Migrations with Flask-Migrate | [video](https://youtu.be/f60YnhnNDaY) | [`part-08`](../../tree/part-08) |
| 09 | Forms, validation and CSRF with Flask-WTF | [video](https://youtu.be/68micNETVZI) | [`part-09`](../../tree/part-09) |
| 10 | Users, password hashing and Flask-Login | [video](https://youtu.be/4WIYXKkFPOQ) | [`part-10`](../../tree/part-10) |

## License

MIT, see [LICENSE](LICENSE).
