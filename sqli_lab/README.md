# Local SQL Injection Lab (Defensive Training)

This lab demonstrates SQL injection in a local SQLite app and shows how prepared statements mitigate it.

## Safety

- Use only in your own local environment.
- Server is bound to `127.0.0.1` by default.
- Never target systems or data you do not own.

## Setup

```bash
cd sqli_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: <http://127.0.0.1:5001>

## Lab pages

- `Login Vulnerable`: dynamic string SQL query (intentionally unsafe).
- `Login Safe`: parameterized query with placeholders.
- `Search Vulnerable`: string-concatenated `LIKE` query.
- `Search Safe`: parameterized `LIKE` query.

## Reset data

Use the `Reset DB` link to recreate the sample users table.
