# MindMitra Model Card

## Intended Use
MindMitra is a supportive **emotional wellness companion**, not a diagnostic, medical, or emergency-response system.

## Active Components (Live vs. Local/Beta)
- **Live (Cloud / Render):**
  - Text emotion classifier (`text_emotion_model.joblib`, scikit-learn) with abstention to `neutral` when confidence is low.
  - Optional Gemini conversational layer (`llm_engine.py`, active when `GEMINI_API_KEY` is configured).
  - Deterministic crisis phrase guardrail (`crisis_detector.py`) applied to both `/chat` and `/community_post`.
  - Typing cadence indicator (client-side speed & correction rate).
- **Local / Beta (Full ML build):**
  - Facial emotion recognition (`FER` / OpenCV / TensorFlow).
  - Voice emotion estimation (`librosa`).
  - Both degrade gracefully to `neutral` when heavy dependencies are unavailable on constrained hosting.

## Known Limitations
- Text emotion models trained primarily on English datasets can misclassify sarcasm, nuance, or code-mixed text (e.g., Hinglish, Marathi-English).
- Keyword-based crisis detection cannot catch every implicit or metaphorical expression of distress.
- Stress pattern summaries and forecasts are heuristic trends, not clinical risk assessments.

## Privacy & Safety
- Camera and microphone stay off until explicitly activated by the user.
- Guest sessions are isolated per browser via `current_owner()`.
- Users can clear local session data via **About & Privacy → Delete My Data**.
- Crisis referrals prominently surface **Tele-MANAS (14416 / 1-800-891-4416)**, **Kiran (1800-599-0019)**, **AASRA (9820466726)**, and **iCALL (9152987821)**.
