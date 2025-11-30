from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/qos")
def qos():
    return jsonify({"qos": "optimized"})

app.run(host="0.0.0.0", port=5002)
