import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "GARR v1 Online ✅",
        "time": datetime.datetime.utcnow().isoformat()
    })

@app.route("/ping")
def ping():
    return jsonify({
        "pong": True,
        "time": datetime.datetime.utcnow().isoformat()
    })

@app.route("/start")
def start():
    return jsonify({"status": "Production démarrée 🚀"})

@app.route("/stop")
def stop():
    return jsonify({"status": "Production arrêtée 🛑"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Render utilise PORT
    print(f"🚀 GARR v1 Server starting on port {port}...")
    app.run(host="0.0.0.0", port=port)
