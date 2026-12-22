# MindMitra Architecture Overview

## Core Web & Database
- `app.py` — Flask server, API routes, multimodal orchestration
- `database.py` — SQLite storage with per-browser guest isolation (`MINDMITRA_DB_PATH` configurable for persistent disks)
- `templates/index.html` — Responsive mobile-first UI (Core Care + collapsible More Tools + 24/7 Help modal)
- `static/style.css` & `static/script.js` — Calm theme, Dark Mode, charts, Live Emotion Meter, Typing Signal pill, offline ambient sound

## Multimodal Emotion Engines
- `emotion.py` / `text_emotion_model.joblib` — Text emotion detection (scikit-learn)
- `voice_emotion_detector.py` — Voice emotion (safe fallback if librosa absent)
- `face_emotion.py` — Facial emotion (safe fallback if FER/OpenCV absent)
- `typing_analyzer.py` — Typing speed & stress cadence
- `emotion_fusion.py` — Combines multimodal signals

## Safety, Support & Interventions
- `crisis_detector.py` — Crisis phrase guardrail (used in `/chat` AND `/community_post`)
- `therapists.py` — Verified India helplines (Tele-MANAS 14416, Kiran, AASRA, iCALL)
- `music_therapy.py` — Emotion-matched calming music links
- `coping_engine.py`, `recovery_engine.py`, `micro_solution_engine.py` — Actionable resets

## Analytics & Growth
- `emotion_profile.py`, `emotion_forecast.py`, `drift_detector.py`, `burnout_detector.py`
- `habit_engine.py`, `habit_tracker.py`, `daily_report.py`, `report_generator.py`
