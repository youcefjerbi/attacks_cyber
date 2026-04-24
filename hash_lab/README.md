# Hashing Lab (SHA-2, SHA-3) + AES-CBC Demo

This lab provides:

- Hashing with SHA-2 (`SHA-256`, `SHA-512`)
- Hashing with SHA-3 (`SHA3-256`, `SHA3-512`)
- AES-CBC encryption/decryption demonstration

## Clarification

AES-CBC is an encryption mode, not a hash function.

## Setup

```bash
cd hash_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: <http://127.0.0.1:5006>

## Suggested exercises

1. In `SHA-2 / SHA-3 Hashing`:
   - Hash the same input twice and verify output stays the same.
   - Change one character and observe a completely different digest.

2. In `AES-CBC Encryption`:
   - Encrypt a message and copy ciphertext, key, and IV.
   - Try decrypting in a new request and observe failure due to changed key/IV.
   - Understand that decryption requires the original key and IV.
