from flask import Flask, jsonify

app = Flask(__name__)


def add(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise ValueError("Arguments must be integers")
    return a + b


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/sum/<int:a>/<int:b>")
def sum_numbers(a, b):
    result = add(a, b)
    return jsonify({"result": result}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
