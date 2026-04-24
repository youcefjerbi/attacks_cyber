# Diffie-Hellman Lab (Concrete Implementation)

This lab demonstrates a concrete Diffie-Hellman key exchange with visible math steps.

## Setup

```bash
cd diffie_hellman_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: <http://127.0.0.1:5007>

## Pages

- `Manual Exchange`: set `p`, `g`, `a`, `b` and compute all DH values.
- `Random Example`: generates random private values and shows matching shared secret.

## What to observe

1. Public values `A` and `B` can travel over insecure channel.
2. Both sides still derive the same shared secret `s`.
3. The secret is never directly transmitted.

## Note

This lab uses small numbers for readability. Real-world deployments use large groups/ECDH and authenticated key exchange.
