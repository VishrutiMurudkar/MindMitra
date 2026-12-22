# MindMitra — AI Emotional Wellness Assistant

MindMitra is a responsive, privacy-first multimodal emotional wellness web app built with Flask and vanilla HTML/CSS/JavaScript.

## Features
- **Multimodal Emotion Analysis:** Text emotion detection (scikit-learn), voice emotion detection (librosa), facial emotion recognition (FER / OpenCV), and live typing stress behavior.
- **Instant Calm & Grounding:** Guided breathing modal with offline Web Audio ambient sound, reset timer (1m / 2m / 5m), and a 5-4-3-2-1 sensory grounding tool.
- **Emotional Analytics & Growth:** Live Emotion Meter, mood trend charts (Chart.js), drift analysis, trigger heatmap, forecasting, self-reflection, and downloadable PDF reports.
- **Supportive Community & Safety:** Peer check-in feed, daily habit builder, music therapy across every emotion, situational quick-start chips, shareable Calm Cards, and a dedicated **Support & Helplines** tab (Tele-MANAS 14416, Kiran, AASRA, iCALL).
- **Multilingual & Mobile-First:** Supports English, Hindi, and Marathi with responsive mobile slide-out navigation and Dark Mode.

## Tech Stack
- **Backend:** Python, Flask, Gunicorn, SQLite
- **AI / ML:** scikit-learn, FER (TensorFlow), OpenCV, librosa, deep-translator
- **Frontend:** HTML, CSS, JavaScript, Chart.js

## Run Locally
    pip install -r requirements.txt
    python app.py

## Production
    gunicorn app:app

> **Note:** MindMitra is a wellness companion and not a substitute for professional medical diagnosis or emergency care. In India, call **Tele-MANAS at 14416** or **1-800-891-4416** (24/7, toll-free).
