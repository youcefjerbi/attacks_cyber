# Same-Origin Policy Lab (Local)

This lab helps you understand what Same-Origin Policy (SOP) means and what it blocks.

## What SOP means

In browsers, an origin is:

- scheme (http/https)
- host (127.0.0.1, localhost, example.com)
- port (5003, 5004, etc.)

Two pages are same-origin only if all three match.

## Lab design

- Target app (victim origin): `http://127.0.0.1:5003`
- Attacker app (different origin): `http://127.0.0.1:5004`

Because ports differ, these are different origins.

## Setup

```bash
cd sop_lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run in two terminals

Terminal 1:

```bash
cd sop_lab/target_app
python app.py
```

Terminal 2:

```bash
cd sop_lab/attacker_app
python app.py
```

Then open:

- Attacker page: <http://127.0.0.1:5004>
- Target page: <http://127.0.0.1:5003>

## Code-injection style exercises

Open attacker page (`http://127.0.0.1:5004`) and use the JavaScript editor section
"Write your own JavaScript payloads". This is your injection point.

Paste one payload at a time and click `Run Payload`.

### Payload A: cross-origin secret read (should fail)

```javascript
const r = await fetch(targetOrigin + "/api/secret");
const body = await r.text();
out("Unexpected success: " + body);
```

Expected: browser blocks JS access to the response body due to SOP/CORS.

### Payload B: cross-origin public read with CORS (should succeed)

```javascript
const r = await fetch(targetOrigin + "/api/public");
const body = await r.text();
out("Public API read: " + body);
```

Expected: succeeds because target endpoint returns `Access-Control-Allow-Origin: *`.

### Payload C: cross-origin iframe DOM read (should fail)

```javascript
const text = frame.contentWindow.document.body.innerText;
out("Unexpected DOM read: " + text);
```

Expected: `SecurityError` because attacker origin cannot read target iframe DOM.

### Payload D: cross-origin navigation (allowed)

```javascript
frame.src = targetOrigin + "/profile?user=bob";
out("Navigation works, DOM read remains blocked.");
```

Expected: iframe URL changes, but reading its document is still blocked.

## Safety

- Local-only training lab.
- Do not deploy publicly.
