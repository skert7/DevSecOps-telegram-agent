from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "AI DevSecOps Telegram Agent Demo App",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "demo-app"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
