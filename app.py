import os

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "dev")


@app.get("/")
def home():
    return jsonify(message="Hello from my homelab pipeline!", version=APP_VERSION)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/add/<int:a>/<int:b>")
def add_numbers(a, b):
    return jsonify(a=a, b=b, result=add(a, b))


def add(a, b):
    return a + b


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
