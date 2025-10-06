import json
import requests
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Permite que o navegador acesse sem CORS

@app.route("/recent")
def recent():
    try:
        r = requests.get("http://149.56.245.34:9008/recent")
        data = r.json()
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000)
