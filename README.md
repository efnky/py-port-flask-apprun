# py-port-flask-apprun 🔴

Flask started with **`python app.py`**, where the code calls
`app.run(host="0.0.0.0", port=5050)`.

## Expected on deploy
**No regex for `app.run(port=N)` → AI fallback (Flask default 5000).** The app
binds 5050 (hardcoded in `app.run`), but the port inference doesn't parse
`app.run(port=...)` and falls back to the Flask default 5000 → routing on 5000
vs app on 5050 → mismatch / no healthy upstream. Verify the inferred port vs the
actual bind (5050).

## Run
```bash
pip install -r requirements.txt
python app.py
```
