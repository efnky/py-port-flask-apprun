from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "py-port-flask-apprun"


if __name__ == "__main__":
    # Hardcoded port, no env var, no literal in a uvicorn-style flag.
    app.run(host="0.0.0.0", port=5050)
