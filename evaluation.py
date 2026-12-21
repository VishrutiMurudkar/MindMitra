"""
Honest evaluation of MindMitra's text emotion model.

It tests on the TEST split: 2,000 sentences the model never saw while training.
It also compares against the old keyword rules, so the improvement is measurable.

Run:  python evaluation.py
Out:  evaluation_results.json, confusion_matrix.png
"""
import json
import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, f1_score)

from train_text_emotion import MODEL_FILE, load_splits

# The app uses these names (the dataset uses joy/love/fear/surprise)
LABEL_TO_APP = {
    "sadness": "sadness",
    "joy": "happiness",
    "love": "happiness",
    "anger": "anger",
    "fear": "anxiety",
    "surprise": "neutral",
}


def old_keyword_rules(text):
    """The first version of MindMitra: simple keyword rules (kept only as a baseline)."""
    text = text.lower()
    if "sad" in text or "tired" in text:
        return "sadness"
    if "anxious" in text or "worried" in text:
        return "anxiety"
    if "happy" in text or "good" in text:
        return "happiness"
    if "angry" in text:
        return "anger"
    return "neutral"


def main():
    _train, _val, (x_test, y_test) = load_splits()
    model = joblib.load(MODEL_FILE)
    pred = model.predict(x_test)

    labels = sorted(set(y_test))
    acc = accuracy_score(y_test, pred)
    macro_f1 = f1_score(y_test, pred, average="macro")
    report = classification_report(y_test, pred, labels=labels, output_dict=True, zero_division=0)

    print("TRAINED MODEL on", len(x_test), "unseen test sentences (6 emotions)")
    print(f"Accuracy: {acc:.3f}   Macro-F1: {macro_f1:.3f}\n")
    print(classification_report(y_test, pred, labels=labels, zero_division=0))

    # Fair comparison with the old keyword rules, using the app's 5 names
    y_true_app = [LABEL_TO_APP[y] for y in y_test]
    model_app = [LABEL_TO_APP[p] for p in pred]
    rules_app = [old_keyword_rules(t) for t in x_test]
    model_app_acc = accuracy_score(y_true_app, model_app)
    rules_app_acc = accuracy_score(y_true_app, rules_app)
    print("COMPARISON (app emotion names)")
    print(f"  Old keyword rules : {rules_app_acc:.3f}")
    print(f"  Trained model     : {model_app_acc:.3f}")

    # Confusion matrix picture
    cm = confusion_matrix(y_test, pred, labels=labels)
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_yticklabels(labels)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title("Text emotion model: confusion matrix (test set)")
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, cm[i, j], ha="center", va="center", fontsize=8)
    fig.tight_layout()
    fig.savefig("confusion_matrix.png", dpi=150)

    with open("evaluation_results.json", "w") as f:
        json.dump({
            "test_sentences": len(x_test),
            "accuracy_6_emotions": round(acc, 4),
            "macro_f1_6_emotions": round(macro_f1, 4),
            "accuracy_app_labels_trained_model": round(model_app_acc, 4),
            "accuracy_app_labels_old_keyword_rules": round(rules_app_acc, 4),
            "per_class": {k: {m: round(v, 3) for m, v in report[k].items()} for k in labels},
        }, f, indent=2)
    print("\nSaved evaluation_results.json and confusion_matrix.png")


if __name__ == "__main__":
    main()
