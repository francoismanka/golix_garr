from flask import Flask, jsonify
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "GARR v1 Online",
        "time": datetime.datetime.utcnow().isoformat()
    })

@app.route('/ping')
def ping():
    return jsonify({"pong": True, "time": datetime.datetime.utcnow().isoformat()})

@app.route('/start')
def start():
    return jsonify({"status": "Production démarrée"})

@app.route('/stop')
def stop():
    return jsonify({"status": "Production arrêtée"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
