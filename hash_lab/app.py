import base64
import hashlib
import os

from flask import Flask, render_template, request
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

app = Flask(__name__)


def aes_cbc_encrypt(plaintext: str, key: bytes, iv: bytes) -> bytes:
    padder = padding.PKCS7(128).padder()
    padded = padder.update(plaintext.encode()) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    return encryptor.update(padded) + encryptor.finalize()


def aes_cbc_decrypt(ciphertext: bytes, key: bytes, iv: bytes) -> str:
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    padded = decryptor.update(ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    raw = unpadder.update(padded) + unpadder.finalize()
    return raw.decode()


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/hash", methods=["GET", "POST"])
def hash_lab():
    text = ""
    hashes = None
    if request.method == "POST":
        text = request.form.get("text", "")
        raw = text.encode()
        hashes = {
            "sha256": hashlib.sha256(raw).hexdigest(),
            "sha512": hashlib.sha512(raw).hexdigest(),
            "sha3_256": hashlib.sha3_256(raw).hexdigest(),
            "sha3_512": hashlib.sha3_512(raw).hexdigest(),
        }
    return render_template("hash.html", text=text, hashes=hashes)


@app.route("/aes-cbc", methods=["GET", "POST"])
def aes_cbc_lab():
    text = ""
    decrypt_input = ""
    enc_output = None
    dec_output = None
    error = None
    key_b64 = None
    iv_b64 = None

    if request.method == "POST":
        action = request.form.get("action", "")
        text = request.form.get("text", "")
        decrypt_input = request.form.get("ciphertext", "")

        key = os.urandom(32)  # AES-256
        iv = os.urandom(16)
        key_b64 = base64.b64encode(key).decode()
        iv_b64 = base64.b64encode(iv).decode()

        if action == "encrypt":
            ciphertext = aes_cbc_encrypt(text, key, iv)
            enc_output = base64.b64encode(ciphertext).decode()
        elif action == "decrypt":
            try:
                data = base64.b64decode(decrypt_input.encode(), validate=True)
                dec_output = aes_cbc_decrypt(data, key, iv)
            except Exception:
                error = (
                    "Decryption failed because key/IV are different each request or ciphertext is invalid."
                )

    return render_template(
        "aes_cbc.html",
        text=text,
        decrypt_input=decrypt_input,
        enc_output=enc_output,
        dec_output=dec_output,
        error=error,
        key_b64=key_b64,
        iv_b64=iv_b64,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006, debug=True)
