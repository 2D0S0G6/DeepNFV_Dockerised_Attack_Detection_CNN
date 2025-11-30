from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/filter")
def firewall():
    return jsonify({"firewall": "allow"})

app.run(host="0.0.0.0", port=5001)
