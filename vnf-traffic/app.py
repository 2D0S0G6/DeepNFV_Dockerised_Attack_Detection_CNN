from flask import Flask, request, jsonify
import numpy as np
import joblib
from tensorflow.keras.models import load_model

app = Flask(__name__)

model = load_model("model.keras")
scaler = joblib.load("scaler.pkl")
encoder = joblib.load("encoder.pkl")

FEATURES = [
    "Flow Duration","Total Fwd Packets","Total Backward Packets",
    "Total Length of Fwd Packets","Total Length of Bwd Packets",
    "Fwd Packet Length Max","Bwd Packet Length Max",
    "Flow Bytes/s","Flow Packets/s"
]

@app.route("/classify", methods=["POST"])
def classify():
    data = request.json
    values = [data[f] for f in FEATURES]
    x = scaler.transform([values])
    pred = model.predict(x)
    label = encoder.inverse_transform([np.argmax(pred)])[0]
    return jsonify({"prediction": label})

app.run(host="0.0.0.0", port=5000)
