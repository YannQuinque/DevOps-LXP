import os

from flask import Flask

app = Flask(__name__)

APP_PORT = int(os.environ.get("APP_PORT", "8080"))
APP_ENV = os.environ.get("APP_ENV", "dev")
EXTERNAL_URL = os.environ.get("EXTERNAL_URL", "")


@app.route("/")
def hello_world():
    return (
        "<p>Hello, World!</p>"
        f"<p>Mode : {APP_ENV}</p>"
        f"<p>URL externe : {EXTERNAL_URL}</p>"
    )


if __name__ == "__main__":
    app.run("0.0.0.0", port=APP_PORT)