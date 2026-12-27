import os
from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/run", methods=["POST"])
def run_code():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "vlad").strip()
    output = f"result 5\n{name}"
    return jsonify({"output": output})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
