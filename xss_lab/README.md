# Local XSS Lab (Defensive Training)

This lab is intentionally built to demonstrate reflected and stored XSS in a **local-only** environment.

## Safety

- Use this only on your own machine.
- Keep it bound to `127.0.0.1` (already configured in `app.py`).
- Do not deploy this app publicly.
- Use only synthetic test data.

## Setup

```bash
cd xss_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open: <http://127.0.0.1:5000>

## What to test

- `Reflected Vulnerable`: input is rendered unsafely (`|safe`), so script tags can execute.
- `Reflected Safe`: input is escaped.
- `Stored Vulnerable`: saved comments are rendered unsafely (`|safe`).
- `Stored Safe`: saved comments are escaped.

Example test payload for learning:

```html
<img src=x onerror=alert('XSS test')>
```

## Reset state

Use the **Reset Comments** button in stored pages to clear in-memory comments.
