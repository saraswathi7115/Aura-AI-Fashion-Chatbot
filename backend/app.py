from flask import Flask, request, jsonify
from flask_cors import CORS
from main import get_ai_response

app = Flask(__name__)
CORS(app)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True)
    if not data or not isinstance(data.get("message"), str):
        return jsonify({"error": "A message string is required"}), 400

    user_message = data["message"].strip()
    if not user_message:
        return jsonify({"error": "A message string is required"}), 400

    try:
        reply = get_ai_response(user_message)
        return jsonify({"reply": reply})
    except RuntimeError as exc:
        return jsonify({"error": str(exc)}), 502
    except Exception:
        app.logger.exception("Unexpected error while generating an AI response")
        return jsonify({"error": "An unexpected server error occurred"}), 500

if __name__ == "__main__":
    app.run(debug=False)
