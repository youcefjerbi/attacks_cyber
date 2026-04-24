# CV React Lab

Modern animated CV website built with React + Vite + Framer Motion, connected to a Flask API.

## Run backend (Flask API)

```bash
cd cv_react_lab/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Backend runs on `http://127.0.0.1:5050`.

## Run frontend (React)

```bash
cd cv_react_lab
npm install
npm run dev
```

Open the printed localhost URL.

## Build production bundle

```bash
npm run build
```

## Update content

Edit `src/data/cvData.js` to update static profile content:

- profile details
- education and experience timeline
- skills/languages

Interactive sections now use backend requests:

- `GET /api/achievements`
- `POST /api/achievements`
- `POST /api/contact`
