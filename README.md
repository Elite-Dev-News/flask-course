# Flask Full Course – Step by Step

The code for the Elite Dev News **Flask Full Course – Step by Step** series: one small app, "Bookmarks",
grown part by part from a single route to a tested, deployed Flask project. Each part has its own tag,
so you can check out exactly the code shown in that video.

Built with Python 3.12, [uv](https://docs.astral.sh/uv/) and Flask 3.1 (plus Flask-SQLAlchemy 3.1 from part 05).

## Run it

```bash
uv sync
uv run flask --app app run --debug
```

Then open http://127.0.0.1:5000/ in your browser.

Part 02: same command, then open http://127.0.0.1:5000/bookmarks/ and http://127.0.0.1:5000/bookmarks/1.

Part 03: the HTML now lives in `templates/` (every page extends `base.html`) and the CSS in `static/style.css`.

Part 04: same command, then open http://127.0.0.1:5000/bookmarks/add and save a bookmark (it stays in memory until
you stop the server). Flash messages need a secret key: the app reads `SECRET_KEY` from the environment and falls
back to `"dev"` on your own machine. Make a real one with
`uv run python -c 'import secrets; print(secrets.token_hex())'` and set it as `SECRET_KEY` anywhere else.

Part 05: same command. Bookmarks now live in a SQLite database (Flask-SQLAlchemy 3.1 with SQLAlchemy 2 typed
models), so they survive a server restart. The first start creates `instance/bookmarks.db` and adds the three
starter bookmarks. To start over with an empty list, stop the server and delete `instance/bookmarks.db`.

Debug mode is for your own machine only. Never turn it on for a server other people can reach.

## Parts

| Part | Topic | Video | Code |
| --- | --- | --- | --- |
| 01 | Hello Flask | [video](https://youtu.be/ZDGvTaI3eOg) | [`part-01`](../../tree/part-01) |
| 02 | Routes and url_for | [video](https://youtu.be/i0r-wzaWBPE) | [`part-02`](../../tree/part-02) |
| 03 | Templates (Jinja) and static files | [video](https://youtu.be/vQoj1ZVPdog) | [`part-03`](../../tree/part-03) |
| 04 | Forms, POST, redirect after POST and flash messages | [video](https://youtu.be/FFc9yoN3xHo) | [`part-04`](../../tree/part-04) |
| 05 | Database with Flask-SQLAlchemy (SQLAlchemy 2) | [video](https://youtu.be/g5oYKCfG1Qc) | [`part-05`](../../tree/part-05) |

## License

MIT, see [LICENSE](LICENSE).
