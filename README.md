# MindMitra — AI Emotional Wellness Assistant

MindMitra is a responsive, privacy-first multimodal emotional wellness web app built with Flask, scikit-learn, and vanilla HTML/CSS/JavaScript.

## Key Features
- **Live Cloud Capabilities:**
  - Text emotion detection (scikit-learn) with abstention to neutral when unsure
  - Context-aware supportive replies via Gemini API (when GEMINI_API_KEY is configured), with varied non-repetitive warm fallbacks
  - Deterministic crisis detection guardrail on both Chat and Community posts
  - Live client-side typing cadence indicator
  - Music therapy recommendations across every emotion + offline Web Audio ambient calm sound
  - Guided breathing modal with 1m / 2m / 5m reset timer and 5-4-3-2-1 sensory grounding
  - Installable PWA shell (manifest.json + service worker) and daily check-in reminders
  - Dedicated Support & Helplines tab (Tele-MANAS 14416, Kiran, AASRA, iCALL)
  - DPDP-friendly Delete My Data control and isolated per-browser guest sessions
- **Local / Beta Capabilities:**
  - Facial emotion recognition (FER / OpenCV / TensorFlow)
  - Voice emotion estimation (librosa)
  - Both degrade safely to neutral when heavy ML dependencies are omitted on lightweight cloud hosting

## Tech Stack
- Backend: Python, Flask, Gunicorn, SQLite (configurable via MINDMITRA_DB_PATH)
- AI / ML: scikit-learn, optional Gemini API (stdlib urllib), FER, OpenCV, librosa, deep-translator
- Frontend: HTML, CSS, JavaScript, Chart.js

## Documentation & Tests
- See ARCHITECTURE.md for module organization
- See MODEL_CARD.md for limitations, abstention behavior, and safety scope
- Run automated safety tests:

    python3 -m unittest test_safety.py -v

## Run Locally
    pip install -r requirements.txt
    python app.py

## Lightweight Production Deploy (Render)
    pip install -r requirements-render.txt
    gunicorn app:app

> Note: MindMitra is an emotional wellness companion and not a substitute for professional medical diagnosis or emergency care. In India, call Tele-MANAS at 14416 or 1-800-891-4416 (24/7, toll-free).
