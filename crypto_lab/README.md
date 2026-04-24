# Symmetric vs Asymmetric Encryption Lab

This lab helps you understand the practical difference between symmetric and asymmetric encryption.

## Concepts

- **Symmetric encryption**: one shared secret key encrypts and decrypts.
- **Asymmetric encryption**: public key encrypts, private key decrypts.

## Setup

```bash
cd crypto_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: <http://127.0.0.1:5005>

## Exercises

1. Go to `Symmetric`
   - Encrypt a message.
   - Decrypt the ciphertext token with the same key.
   - Click `Reset Keys` and try decrypting old ciphertext again (should fail).

2. Go to `Asymmetric`
   - Encrypt using the displayed public key.
   - Decrypt using server-held private key.
   - Click `Reset Keys` and try decrypting old ciphertext again (should fail).

## What to observe

- Symmetric requires both parties to share and protect the same key.
- Asymmetric allows safe key distribution via public key sharing.
- Real systems often combine both (hybrid encryption).
