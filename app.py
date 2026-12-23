from llm_engine import generate_warm_reply, get_llm_status
import json as _json
import time
from database import current_owner

LIVE_EMOTIONS = {}  # owner -> {"voice": (emotion, time), "face": (emotion, time)}


def set_live(kind, emotion):
    LIVE_EMOTIONS.setdefault(current_owner(), {})[kind] = (emotion, time.time())


def get_live(kind, max_age=30):
    item = LIVE_EMOTIONS.get(current_owner(), {}).get(kind)
    if item and item[0] and time.time() - item[1] <= max_age:
        return item[0]
    return None

import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

from flask import Flask, request, jsonify, render_template, session, redirect, send_file

# Database
from database import (
    init_db,
    save_mood,
    get_mood_history,
    save_journal,
    analyze_mood,
    create_user,
    check_user,
    save_memory,
    get_recent_memory,
    detect_emotion_patterns,
    save_daily_mood,
    save_theme,
    add_community_post,
    get_community_posts
)

# AI modules
from emotion import detect_emotion
from context_detector import detect_context
from personality_engine import get_personality_response
from coping_engine import get_coping_technique
from burnout_detector import detect_burnout
from crisis_detector import detect_crisis
from therapist_engine import therapist_followup
from therapist_mode import therapist_response

from memory_engine import detect_emotional_pattern, recall_emotional_context
from emotion_memory import emotional_memory_analysis

from emotion_cluster import cluster_emotions
from trigger_detector import detect_trigger
from drift_detector import detect_drift

from emotion_profile import generate_user_profile
from emotion_forecast import predict_next_emotion
from growth_analyzer import analyze_growth, predict_trend

from risk_predictor import predict_emotional_risk
from intervention_engine import detect_intervention_need

from smart_recommender import generate_smart_recommendations
from recovery_engine import get_recovery_plan
from recommendations import get_recommendations
from micro_solution_engine import get_micro_solutions

from voice_emotion_detector import detect_voice_emotion
from typing_analyzer import detect_typing_stress

from translator import translate_text, translate_to_english
from support_resources import get_support_resources

from emotion_theme_detector import detect_emotional_theme
from emotional_stability import calculate_stability
from emotion_heatmap import analyze_emotional_heatmap
from emotion_personality import generate_emotional_personality

from emotional_growth import analyze_emotional_growth



from self_reflection import generate_self_reflection

from emotion_fusion import fuse_emotions

from music_therapy import recommend_music

from emotion_state_model import calculate_emotional_state

# Analytics
from mood_score import calculate_mood_score
from insight_engine import generate_behavioral_insight
from growth_analyzer import analyze_growth, predict_trend
from report_generator import generate_pdf
from habit_engine import get_daily_habit

from emotion_forecast import predict_next_emotion
from habit_tracker import update_streak, get_daily_habit

from typing_analyzer import detect_typing_stress

from trigger_analyzer import analyze_triggers

from daily_report import generate_daily_report

app = Flask(__name__)
import secrets
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

conversation_context = []
ai_mode = "auto"

init_db()

# homepage
@app.route("/")
def home():
    return render_template("index.html")

# authentication
@app.route("/signup", methods=["POST"])
def signup():
    username = request.json["username"]
    password = request.json["password"]
    if not create_user(username, password):
        return jsonify({"message": "Username already taken"})
    return jsonify({"message": "Account created successfully"})

@app.route("/login", methods=["POST"])
def login():
    username = request.json["username"]
    password = request.json["password"]
    user = check_user(username, password)
    if user:
        session["user"] = username
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"})

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

# set mood

@app.route("/set_mode", methods=["POST"])
def change_ai_mode():

    global ai_mode
    data = request.json
    ai_mode = data["mode"]

    return jsonify({
        "message": "AI personality updated",
        "mode": ai_mode
    })

# CHAT ENGINE
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data["message"]
    language = data.get("language", "en")

    user_message_lower = user_message.lower()

    translated_message = translate_to_english(user_message)

    trigger = detect_trigger(user_message)

    typing_time = data.get("typing_time", 1)
    typing_state = detect_typing_stress(typing_time, len(user_message))

    # Detect theme
    theme = detect_emotional_theme(user_message)
    if theme:
        save_theme(theme)

    # Crisis detection
    if detect_crisis(user_message_lower):
        return jsonify({
            "response": "I'm really sorry you're feeling this way. You are not alone and your life matters. 💛 Please talk to someone right now: Tele-MANAS (free, 24x7) 14416, or call 112 if you are in immediate danger. If a family member or friend is nearby, please tell them how you feel.",
            "emotion": "crisis"
        })

    # Greeting
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    if user_message_lower in greetings:
        return jsonify({
            "response": "Hello! 🌿 I'm here to listen and support you. How are you feeling today?",
            "emotion": "neutral"
        })

    # DIRECT REQUESTS (not feelings): answer them straight away
    if "focus" in user_message_lower and "tip" in user_message_lower:
        return jsonify({
            "response": "Here are a few simple ways to focus 🎯 • Pick ONE task and write it down • Work for 25 minutes, then rest for 5 (the Pomodoro method) • Put your phone out of reach • Drink some water and take 3 slow breaths before you start. Want a guided breathing exercise first? Just ask.",
            "emotion": "neutral"
        })

    if "breathing" in user_message_lower and "exercise" in user_message_lower:
        return jsonify({
            "response": "Let's try box breathing 🌿 • Breathe in for 4 seconds • Hold for 4 • Breathe out for 4 • Hold for 4. Repeat 4 times, slowly. You can also press the 🌬 Breathing Exercise button for a guided animation.",
            "emotion": "neutral"
        })

    # TEXT EMOTION
    try:
        text_emotion = detect_emotion(translated_message.lower())
    except:
        text_emotion = "neutral"

    voice_emotion = get_live("voice")
    face_emotion = get_live("face")
    print("EMOTIONS text=%s voice=%s face=%s" % (text_emotion, voice_emotion, face_emotion))

    # MULTIMODAL FUSION
    emotion = fuse_emotions(
        text_emotion=text_emotion,
        voice_emotion=voice_emotion,
        face_emotion=face_emotion,
        typing_state=typing_state
    )

    # SESSION EMOTION HISTORY
    if "emotion_history" not in session:
        session["emotion_history"] = []

    history = session["emotion_history"]

    history.append(emotion)

    if len(history) > 10:
        history.pop(0)

    session["emotion_history"] = history

    state, distribution = calculate_emotional_state(history)

    # SAVE DATA
    save_mood(user_message_lower, emotion)

    if emotion in ["stress", "anxiety", "sadness"]:
        save_memory(f"{emotion}:{user_message_lower}")

    memory = get_recent_memory()

    context = detect_context(user_message_lower)

    burnout = detect_burnout(user_message_lower)

    # AI ANALYTICS
    pattern = detect_emotional_pattern()
    insight = generate_behavioral_insight()
    prediction = predict_emotional_risk()
    trend = predict_trend()
    intervention = detect_intervention_need()
    memory_insight = emotional_memory_analysis()

    followup = therapist_followup(emotion)

    # BUILD RESPONSE (Warm, natural reply first; technical signals separated into ai_context)
    reply_parts = [get_personality_response(emotion, ai_mode)]
    if burnout:
        reply_parts.append("It also sounds like you might be carrying signs of burnout—be extra gentle with your pace.")
    if followup:
        reply_parts.append(followup)
    _llm_reply = generate_warm_reply(user_message, emotion, language, owner=current_owner())
    response = _llm_reply if _llm_reply else " ".join(p for p in reply_parts if p and str(p).strip())

    # Collect helpful analytics separately (skip empty / "insufficient data" noise)
    raw_signals = [memory_insight, pattern, insight, prediction, trend, intervention]
    ai_context = [
        s for s in raw_signals
        if s and str(s).strip() and "insufficient data" not in str(s).lower()
    ]

    response = translate_text(response, language)

    # SUPPORT TOOLS
    recommendations = generate_smart_recommendations(emotion, context, trigger)
    solutions = get_micro_solutions(emotion)
    music_links = recommend_music(emotion)
    recovery_plan = get_recovery_plan(emotion)
    technique = get_coping_technique(emotion)
    resources = get_support_resources(emotion)

    return jsonify({
        "response": response,
        "emotion": emotion,
        "ai_context": ai_context,
        "ai_source": get_llm_status()["last_mode"],
        "recommendations": recommendations,
        "micro_solutions": solutions,
        "recovery_plan": recovery_plan,
        "therapy": therapist_response(emotion),
        "technique": technique,
        "resources": resources,
        "music": music_links
    })


# JOURNALING
@app.route("/journal", methods=["POST"])
def journal():
    entry = request.json["entry"]
    emotion = detect_emotion(entry)
    save_journal(entry, emotion)
    return jsonify({
        "emotion": emotion,
        "message": "Your thoughts have been saved safely."
    })


# MOOD HISTORY
@app.route("/mood_history")
def mood_history():
    data = get_mood_history()
    emotions = []
    timestamps = []
    for row in data:
        emotions.append(row[0])
        timestamps.append(row[1])
    return jsonify({
        "emotions": emotions,
        "timestamps": timestamps
    })

@app.route("/emotional_personality")
def emotional_personality():

    profile = generate_emotional_personality()

    return jsonify({
        "profile": profile
    })


# WELLNESS REPORT
@app.route("/wellness_report")
def wellness_report():
    summary, most_common = analyze_mood()
    score = calculate_mood_score(summary)
    insight = generate_behavioral_insight()
    if score <= 3:
        suggestion = "You may be experiencing emotional strain. Consider relaxation or talking to someone."

    elif score <= 6:
        suggestion = "Your mood seems moderate. A short break or self-care activity could help."

    else:
        suggestion = "Your emotional state looks positive. Keep maintaining healthy habits."

    return jsonify({
        "summary": summary,
        "most_common": most_common,
        "score": score,
        "suggestion": suggestion,
        "insight": insight
    })


# EMOTION PATTERNS
@app.route("/emotion_patterns")
def emotion_patterns():
    patterns = detect_emotion_patterns()
    return jsonify({
        "patterns": patterns
    })



# REPORT DOWNLOAD
@app.route("/download_report")
def download_report():
    summary, most_common = analyze_mood()
    score = calculate_mood_score(summary)
    insight = generate_behavioral_insight()
    filename = generate_pdf(summary, score, insight)
    return send_file(filename, as_attachment=True)

# DAILY CHECKIN
@app.route("/daily_checkin", methods=["POST"])

def daily_checkin():

    mood = request.json["mood"]

    save_daily_mood(mood)

    habit = get_daily_habit(mood)

    streak = update_streak()

    return jsonify({
        "message":"Check-in saved",
        "habit":habit,
        "streak":streak
    })

# GROWTH DASHBOARD
@app.route("/growth_dashboard")
def growth_dashboard():
    summary, most_common = analyze_mood()
    score, insight = analyze_growth(summary)
    trend = predict_trend()
    profile = cluster_emotions()
    drift = detect_drift()

    return jsonify({
        "summary": summary,
        "score": score,
        "insight": insight,
        "trend":trend,
        "profile":profile,
        "drift":drift
    })


@app.route("/emotion_profile")
def emotion_profile():

    summary, most_common = analyze_mood()

    # Emotional stability score
    score = calculate_mood_score(summary)

    # AI trend prediction
    prediction = predict_trend()

    return jsonify({
        "most_common": most_common,
        "stability": score,
        "prediction": prediction
    })


@app.route("/emotion_forecast")
def emotion_forecast():
    prediction = predict_next_emotion()
    return jsonify({
        "prediction": prediction
    })


@app.route("/emotional_stability")
def emotional_stability():

    score, trend, risk = calculate_stability()

    return jsonify({
        "score": score,
        "trend": trend,
        "risk": risk
    })

@app.route("/emotional_growth")

def emotional_growth():
    score, insight = analyze_emotional_growth()
    return jsonify({
        "score": score,
        "insight": insight
    })

@app.route("/emotion_heatmap")
def emotion_heatmap():

    heatmap = analyze_emotional_heatmap()

    return jsonify({
        "heatmap": heatmap
    })



@app.route("/voice_emotion", methods=["POST"])

def voice_emotion():

    file = request.files["audio"]
    filepath = "temp_audio.webm"
    file.save(filepath)


    try:
        emotion = detect_voice_emotion(filepath)
    except Exception as e:
        print("Voice error:", e)
        emotion = None
    set_live("voice", emotion)

    return jsonify({
        "emotion": emotion
    })


@app.route("/habit_streak")

def habit_streak():

    streak = update_streak()

    return jsonify({
        "streak": streak,
        "habit": "Take a 2-minute breathing pause today"
    })

@app.route("/emotional_risk")

def emotional_risk():

    risk = predict_emotional_risk()

    return jsonify({
        "risk": risk
    })

@app.route("/community_post", methods=["POST"])

def community_post():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"message": "Please write a supportive message first."}), 400
    if len(message) > 500:
        return jsonify({"message": "Please keep posts under 500 characters."}), 400
    if detect_crisis(message):
        return jsonify({
            "message": "We care about you—your message wasn't posted publicly so you stay safe. Please call Tele-MANAS (14416 / 1-800-891-4416, 24/7 toll-free), Kiran (1800-599-0019), or AASRA (9820466726).",
            "crisis": True
        }), 200
    add_community_post(message)
    return jsonify({"message": "Post shared warmly."})


@app.route("/community_feed")

def community_feed():
    posts = get_community_posts()
    return jsonify({"posts":posts})

@app.route("/therapists")

def therapists():
    from therapists import get_therapists
    return jsonify({"therapists": get_therapists()})


@app.route("/ai_reflection")
def ai_reflection():
    reflection = generate_self_reflection()
    return jsonify({
        "reflection": reflection
    })

@app.route("/trigger_analysis")
def trigger_analysis():
    triggers = analyze_triggers()
    return jsonify({
        "triggers": triggers
    })

@app.route("/daily_report")
def daily_report():
    report = generate_daily_report()
    return jsonify(report)


# FACE EMOTION
FACE_TO_APP = {
    "happy": "happiness",
    "sad": "sadness",
    "angry": "anger",
    "fear": "anxiety",
    "disgust": "stress",
    "surprise": "neutral",
    "neutral": "neutral",
}

@app.route("/face_emotion", methods=["POST"])
def face_emotion_route():

    file = request.files.get("image")
    if file is None:
        return jsonify({"emotion": None, "error": "no image"}), 400

    import tempfile
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        file.save(tmp.name)
        path = tmp.name

    try:
        from face_emotion import detect_face_emotion
        raw = detect_face_emotion(path)
    except Exception as e:
        print("Face error:", e)
        raw = None
    finally:
        os.remove(path)

    emotion = FACE_TO_APP.get(raw) if raw else None
    set_live("face", emotion)
    return jsonify({"emotion": emotion})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

@app.route("/api/model_info")
def model_info():
    info = {"privacy": "Camera and mic stay off until clicked. Guest sessions are isolated per browser."}
    for fname in ("training_summary.json", "evaluation_results.json"):
        try:
            with open(fname, "r", encoding="utf-8") as f:
                info[fname.replace(".json", "")] = _json.load(f)
        except Exception:
            pass
    return jsonify(info)


@app.route("/api/delete_my_data", methods=["POST"])
def delete_my_data():
    try:
        from database import get_connection, current_owner
        owner = current_owner()
        conn = get_connection()
        cur = conn.cursor()
        for table in ("mood_history", "journal_entries"):
            try:
                cur.execute(f"DELETE FROM {table} WHERE owner = ?", (owner,))
            except Exception:
                pass
        conn.commit()
        conn.close()
        return jsonify({"message": "Your personal session entries have been cleared."})
    except Exception:
        return jsonify({"message": "Could not clear data right now."}), 500


@app.route("/api/ai_status")
def ai_status():
    return jsonify(get_llm_status())
