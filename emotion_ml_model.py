import pandas as pd
from sklearn.linear_model import LogisticRegression
from database import get_mood_history

emotion_map = {
    "happiness": 5,
    "neutral": 3,
    "stress": 2,
    "anxiety": 2,
    "sadness": 1,
    "anger": 1
}

def train_model():

    data = get_mood_history()

    if len(data) < 10:
        return None

    emotions = [row[0] for row in data]

    values = [emotion_map.get(e,3) for e in emotions]

    df = pd.DataFrame({
        "emotion_value": values
    })

    df["risk"] = df["emotion_value"].apply(
        lambda x: 1 if x <= 2 else 0
    )

    X = df[["emotion_value"]]
    y = df["risk"]

    model = LogisticRegression()
    model.fit(X,y)

    return model



def predict_emotional_risk():

    model = train_model()

    if model is None:
        return None

    data = get_mood_history()

    latest = data[-1][0]

    value = emotion_map.get(latest,3)

    prediction = model.predict([[value]])[0]

    if prediction == 1:
        return "AI Prediction: Your recent emotional patterns suggest increased emotional stress risk."

    else:
        return "AI Prediction: Your emotional patterns appear stable."