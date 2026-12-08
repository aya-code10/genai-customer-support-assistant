from flask import Flask, request, jsonify, render_template
from model import llama_response, granite_response, mistral_response
import time

app = Flask(__name__)

MODELS = {
    "llama": llama_response,
    "granite": granite_response,
    "mistral": mistral_response
}


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message")
    model = data.get("model")

    if not user_message or not model:
        return jsonify({
            "error": "Missing message or model selection"
        }), 400

    if model not in MODELS:
        return jsonify({
            "error": "Invalid model selection"
        }), 400

    system_prompt = (
        "You are an AI assistant helping with customer inquiries. "
        "Provide a helpful and concise response."
    )

    start_time = time.perf_counter()

    try:
        result = MODELS[model](system_prompt, user_message)

        result["duration"] = round(
            time.perf_counter() - start_time, 2
        )

        return jsonify(result)

    except Exception:
        app.logger.exception("AI generation failed")
        return jsonify({
            "error": "Failed to generate AI response"
        }), 500


if __name__ == "__main__":
    app.run(debug=False)