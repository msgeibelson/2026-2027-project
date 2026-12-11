# Style Companion

A conversational AI stylist that learns taste, fit preferences and wardrobe knowledge over time. Working project name only.

## Milestone 1 — local foundation
React + TypeScript frontend, FastAPI backend, SQLite persistence. Includes a saved demo chat, editable optional style and fit profile, and lookbook folders with permission-confirmed image uploads or text notes. No AI model or shopping search is connected yet. No third-party imagery is bundled.

**Local single-user development only. Do not deploy publicly:** no authentication, account isolation, hardened upload processing or production security. Use fictional profile data for development. The local database and environment files are ignored by Git.

## Run locally (macOS)
Prerequisites: Python 3.10+, Node 22.12+ (or a newer supported LTS), npm, Git.

In Terminal 1, from this directory:
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
In Terminal 2, from the project root:
```bash
cd frontend
npm install
npm run dev
```
Open the local address printed by Vite (usually http://127.0.0.1:5173). API documentation: http://127.0.0.1:8000/docs.

## Try it
1. Edit and save your style and fit profile; refresh and confirm persistence.
2. Create a Lookbook folder and save a text note or your own permitted image.
3. Send a demo chat message and refresh to see the saved conversation.

## Roadmap
See [product brief](docs/product.md) and [architecture](docs/architecture.md).
