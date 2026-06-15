from flask import Flask, jsonify
import socket
import datetime

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Cloud Run",
        "Name": "Samuel Baraka"  
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/info")
def info():
    return jsonify({
        "hostname": socket.gethostname(),
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    })


if __name__ == "__main__":
    # Cloud Run injects the PORT env var, but default to 8080
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
