from sklearn.metrics import accuracy_score, classification_report

true_labels = [
    "sadness",
    "happiness",
    "anger",
    "anxiety",
    "neutral"
]

predicted_labels = [
    "sadness",
    "happiness",
    "anger",
    "stress",
    "neutral"
]

accuracy = accuracy_score(true_labels, predicted_labels)

print("Accuracy:", accuracy)

print(classification_report(true_labels, predicted_labels))