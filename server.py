from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

TAVUS_API_KEY = "00f1756320b441a0b0d108d5bc04621c"
TAVUS_BASE_URL = "https://tavusapi.com/v2"

@app.route("/conversation")
def create_conversation():
    persona_id = "pdced222244b"
    replica_id = "rfe12d8b9597"

    payload = {
        "persona_id": persona_id,
        "replica_id": replica_id
    }

    headers = {
        "x-api-key": TAVUS_API_KEY,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(f"{TAVUS_BASE_URL}/conversations", json=payload, headers=headers, timeout=15)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
