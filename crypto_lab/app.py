import base64

from flask import Flask, redirect, render_template, request, url_for
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives import hashes

app = Flask(__name__)


def generate_state():
    symmetric_key = Fernet.generate_key()
    fernet = Fernet(symmetric_key)

    rsa_private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    rsa_public_key = rsa_private_key.public_key()

    return {
        "fernet": fernet,
        "symmetric_key": symmetric_key.decode(),
        "rsa_private_key": rsa_private_key,
        "rsa_public_key": rsa_public_key,
    }


state = generate_state()


def serialize_public_key(pub_key):
    key_bytes = pub_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return key_bytes.decode()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/reset")
def reset():
    global state
    state = generate_state()
    return redirect(url_for("home"))


@app.route("/symmetric", methods=["GET", "POST"])
def symmetric():
    encrypted = None
    decrypted = None
    error = None
    message = ""
    token_input = ""

    if request.method == "POST":
        action = request.form.get("action", "")
        message = request.form.get("message", "")
        token_input = request.form.get("token", "")

        if action == "encrypt":
            encrypted = state["fernet"].encrypt(message.encode()).decode()
        elif action == "decrypt":
            try:
                decrypted = state["fernet"].decrypt(token_input.encode()).decode()
            except InvalidToken:
                error = "Decryption failed. Wrong key or corrupted ciphertext."

    return render_template(
        "symmetric.html",
        shared_key=state["symmetric_key"],
        encrypted=encrypted,
        decrypted=decrypted,
        error=error,
        message=message,
        token_input=token_input,
    )


@app.route("/asymmetric", methods=["GET", "POST"])
def asymmetric():
    ciphertext_b64 = None
    decrypted = None
    error = None
    message = ""
    ciphertext_input = ""

    if request.method == "POST":
        action = request.form.get("action", "")
        message = request.form.get("message", "")
        ciphertext_input = request.form.get("ciphertext", "")

        if action == "encrypt":
            ciphertext = state["rsa_public_key"].encrypt(
                message.encode(),
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None,
                ),
            )
            ciphertext_b64 = base64.b64encode(ciphertext).decode()
        elif action == "decrypt":
            try:
                raw = base64.b64decode(ciphertext_input.encode(), validate=True)
                plaintext = state["rsa_private_key"].decrypt(
                    raw,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None,
                    ),
                )
                decrypted = plaintext.decode()
            except Exception:
                error = "Decryption failed. Private key mismatch or invalid ciphertext."

    return render_template(
        "asymmetric.html",
        public_key_pem=serialize_public_key(state["rsa_public_key"]),
        ciphertext_b64=ciphertext_b64,
        decrypted=decrypted,
        error=error,
        message=message,
        ciphertext_input=ciphertext_input,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5005, debug=True)
