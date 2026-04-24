# Security Concepts Violation Lab (Local)

This lab provides concrete, intentionally insecure examples for:

- Confidentiality
- Integrity
- Availability
- Authenticity
- Accountability
- Privacy

## Safety

- Run only on your own machine.
- Keep the app local (`127.0.0.1`).
- Use synthetic/fake data only.
- Never deploy this intentionally insecure app publicly.

## Setup

```bash
cd security_concepts_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: <http://127.0.0.1:5002>

## Included scenarios

- `Confidentiality`: payroll is exposed without access control.
- `Integrity`: anyone can edit student grades.
- `Availability`: anyone can toggle maintenance mode.
- `Authenticity`: app trusts spoofable identity headers.
- `Accountability`: destructive actions happen with no logs.
- `Privacy`: excessive sensitive data collection and public display.

Use the `Reset` link in the app navbar to restore default state.
