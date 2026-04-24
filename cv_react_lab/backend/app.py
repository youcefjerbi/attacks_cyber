from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

achievements = [
    "Building hands-on cybersecurity labs in React and Flask (XSS, SQLi, SOP, Crypto, Diffie-Hellman).",
    "Deepening practical security engineering through protocol-focused and browser-security experiments.",
    "Growing full-stack engineering skills with modern UI design and animated React interfaces.",
]

contact_requests = []


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/api/achievements")
def get_achievements():
    return jsonify({"items": achievements})


@app.post("/api/achievements")
def add_achievement():
    payload = request.get_json(silent=True) or {}
    text = (payload.get("text") or "").strip()
    if not text:
        return jsonify({"error": "Achievement text is required"}), 400
    achievements.insert(0, text)
    return jsonify({"message": "Achievement added", "items": achievements})


@app.post("/api/contact")
def contact():
    payload = request.get_json(silent=True) or {}
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    message = (payload.get("message") or "").strip()

    if not name or not email or not message:
        return jsonify({"error": "name, email and message are required"}), 400

    entry = {"name": name, "email": email, "message": message}
    contact_requests.append(entry)

    return jsonify(
        {
            "message": "Request received successfully",
            "stored_requests": len(contact_requests),
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
