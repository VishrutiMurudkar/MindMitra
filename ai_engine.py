from emotion import detect_emotion
from trigger_detector import detect_trigger
from burnout_detector import detect_burnout
from drift_detector import detect_drift
from emotion_forecast import predict_trend
from recommendations import get_recommendations
from coping_engine import get_coping_technique


def process_message(message):

    result = {}

    # Emotion detection
    emotion = detect_emotion(message)
    result["emotion"] = emotion

    # Trigger detection
    trigger = detect_trigger(message)
    result["trigger"] = trigger

    # Burnout detection
    burnout = detect_burnout(message)
    result["burnout"] = burnout

    # Drift detection
    drift = detect_drift()
    result["drift"] = drift

    # Forecast prediction
    forecast = predict_trend()
    result["forecast"] = forecast

    # Recommendations
    recommendations = get_recommendations(emotion, trigger)
    result["recommendations"] = recommendations

    # Coping technique
    technique = get_coping_technique(emotion)
    result["technique"] = technique

    return result