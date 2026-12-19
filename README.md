# Flask Full Course – Step by Step

The code for the Elite Dev News **Flask Full Course – Step by Step** series: one small app, "Bookmarks",
grown part by part from a single route to a tested, deployed Flask project. Each part has its own tag,
so you can check out exactly the code shown in that video.

Built with Python 3.12, [uv](https://docs.astral.sh/uv/) and Flask 3.1.

## Run it

```bash
uv sync
uv run flask --app app run --debug
```

Then open http://127.0.0.1:5000/ in your browser.

Part 02: same command, then open http://127.0.0.1:5000/bookmarks/ and http://127.0.0.1:5000/bookmarks/1.

Part 03: the HTML now lives in `templates/` (every page extends `base.html`) and the CSS in `static/style.css`.

Debug mode is for your own machine only. Never turn it on for a server other people can reach.

## Parts

| Part | Topic | Video | Code |
| --- | --- | --- | --- |
| 01 | Hello Flask | [video](https://youtu.be/ZDGvTaI3eOg) | [`part-01`](../../tree/part-01) |
| 02 | Routes and url_for | [video](https://youtu.be/i0r-wzaWBPE) | [`part-02`](../../tree/part-02) |
| 03 | Templates (Jinja) and static files | [video](https://youtu.be/vQoj1ZVPdog) | [`part-03`](../../tree/part-03) |

## License

MIT, see [LICENSE](LICENSE).
