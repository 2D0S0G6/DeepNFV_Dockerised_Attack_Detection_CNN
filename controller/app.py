from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/orchestrate")
def orchestrate():
    return jsonify({"status":"controller running"})

app.run(host="0.0.0.0", port=6000)
