from flask import Flask, request, jsonify
from npl_train_model import get_model
from utils import compute_chat_reply

app = Flask(__name__)

# Load or train model on startup
model, vectorizer = get_model()


@app.route("/predict", methods=["POST"])
def predict_intent():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "Missing 'text' in request body"}), 400

    user_text = data["text"]
    text_vec = vectorizer.transform([user_text])
    intent = model.predict(text_vec)[0]
    reply = compute_chat_reply(intent)

    return jsonify({"intent": reply}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)