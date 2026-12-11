# Uzbekistan AI 3D Hologram Guide — AI backend edition

Responsive frontend + FastAPI backend + OpenAI Responses API integration.

## 1. Requirements
- Python 3.10+
- OpenAI API key (API usage is billed separately; ChatGPT subscription does not include API credit)

## 2. Run on Windows
1. Extract this ZIP archive.
2. Open the project folder in Terminal / PowerShell.
3. Create a virtual environment:
   `py -m venv .venv`
4. Activate it:
   ` .venv\Scripts\Activate.ps1 `
5. Install packages:
   `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and place your API key after `OPENAI_API_KEY=`.
   Never share this file or upload it to GitHub.
7. Start the app:
   `uvicorn app:app --reload`
8. Open `http://127.0.0.1:8000` in Chrome.

## 3. macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add OPENAI_API_KEY
uvicorn app:app --reload
```

## 4. API check
- Health: `http://127.0.0.1:8000/api/health`
- Chat: `POST /api/chat` with JSON `{ "message": "Registon haqida aytib bering", "language": "uz", "history": [] }`

## 5. Deploy globally
A `render.yaml` blueprint is included as a deployment starting point. Create a new Web Service from this project in a hosting provider, set the secret `OPENAI_API_KEY` in its environment settings, and deploy. Free-tier availability, sleep behavior, and limits depend on the provider and may change. Do not commit `.env`.

## Features
- Uzbek / English / Russian interface
- Four pilot heritage destinations from the project concept
- Real AI chat through the server-side OpenAI Responses API
- Conversation context (last 8 messages)
- Browser text-to-speech
- Local knowledge fallback if the API server is unavailable

## Important limitations
This is a web application prototype, not a physical hologram installation. True 3D avatar animation, camera-based AR, QR scanning, user accounts, persistent database, and production monitoring are not implemented. Browser speech synthesis uses voices available on the visitor's device and is not a dedicated neural voice service. API calls require an active API account and may incur charges.


## Heritage catalogue (expanded)
The homepage now includes 12 heritage destinations across Samarkand, Bukhara, Khiva, Tashkent and Shahrisabz. Selecting a destination opens `place.html` in a new browser tab with a dedicated history, significance, fact and visitor-notes page. The detail page supports Uzbek, English and Russian. Content is an educational overview; check current opening hours, access rules and conservation restrictions with the site before visiting.


## Heritage + capabilities edition (V3)
- 12 heritage entries open their own `place.html` pages in a new tab.
- Every capability card and technology card opens a dedicated `project-detail.html` page in a new tab.
- Detail pages explain the concept, workflow, implementation stages and current prototype status.
- AR detail includes an OpenStreetMap preview (internet required).
- The animated 3D-style hero is a CSS concept visual, not a production 3D model. Actual Blender/Unreal assets, camera AR, QR scanning, neural voice and physical hologram hardware require separate development and equipment.
- The technology and feature pages distinguish planned project capabilities from what is currently implemented in this web prototype.
