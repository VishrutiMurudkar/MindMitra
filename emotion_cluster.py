from sklearn.cluster import KMeans
import numpy as np
from database import get_mood_history

def cluster_emotions():

    data = get_mood_history()

    # if no data yet
    if not data:
        return "No emotional history yet"
    
    if len(data) < 2:
        return "Not enough emotional data yet"

    emotions = [row[0] for row in data]

    mapping = {
        "stress": 1,
        "anxiety": 2,
        "sadness": 3,
        "anger": 4,
        "happiness": 5,
        "neutral": 6
    }

    numeric = [mapping.get(e,0) for e in emotions]

    X = np.array(numeric).reshape(-1,1)

    # dynamic cluster size
    clusters = min(3, len(X))

    model = KMeans(n_clusters=clusters, n_init=10)

   
    model.fit(X)

    labels = model.labels_

    dominant_cluster = int(np.bincount(labels).argmax())

    return f"Cluster {dominant_cluster} emotional pattern"