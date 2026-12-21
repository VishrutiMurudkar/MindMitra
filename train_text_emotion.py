"""
Train the text emotion model used by MindMitra.

Method: TF-IDF (turns words into numbers) + a simple linear classifier.
It is the same recipe as the CodSoft spam project, but with 6 emotions.

Data:  dair-ai/emotion (public dataset: 16,000 train / 2,000 validation / 2,000 test)
Run:   python train_text_emotion.py
"""
import json
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC

MODEL_FILE = "text_emotion_model.joblib"
SUMMARY_FILE = "training_summary.json"


def load_splits():
    """Return (train, validation, test), each as (list_of_texts, list_of_label_names)."""
    from datasets import load_dataset

    data = load_dataset("dair-ai/emotion")
    names = data["train"].features["label"].names

    def get(split):
        texts = list(data[split]["text"])
        labels = [names[i] for i in data[split]["label"]]
        return texts, labels

    return get("train"), get("validation"), get("test")


def make_candidates():
    def tfidf():
        return TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)

    return {
        "Naive Bayes": make_pipeline(tfidf(), MultinomialNB()),
        "Logistic Regression": make_pipeline(
            tfidf(), LogisticRegression(max_iter=2000, class_weight="balanced")
        ),
        "Linear SVM": make_pipeline(tfidf(), LinearSVC(class_weight="balanced")),
    }


def main():
    (x_train, y_train), (x_val, y_val), _test = load_splits()
    print("Training examples:", len(x_train), "| validation examples:", len(x_val))

    results = {}
    best_name, best_model, best_f1 = None, None, -1.0

    for name, model in make_candidates().items():
        model.fit(x_train, y_train)
        pred = model.predict(x_val)
        acc = accuracy_score(y_val, pred)
        macro_f1 = f1_score(y_val, pred, average="macro")
        results[name] = {"validation_accuracy": round(acc, 4), "validation_macro_f1": round(macro_f1, 4)}
        print(f"{name:20s} accuracy={acc:.3f}  macro-F1={macro_f1:.3f}")
        if macro_f1 > best_f1:
            best_name, best_model, best_f1 = name, model, macro_f1

    print("\nChosen model (best macro-F1 on validation):", best_name)
    joblib.dump(best_model, MODEL_FILE)
    with open(SUMMARY_FILE, "w") as f:
        json.dump({"chosen": best_name, "validation": results}, f, indent=2)
    print("Saved", MODEL_FILE, "and", SUMMARY_FILE)
    print("Next step: python evaluation.py   (tests on data the model has never seen)")


if __name__ == "__main__":
    main()
