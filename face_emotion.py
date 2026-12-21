from fer.fer import FER
import cv2

detector = FER(mtcnn=False)

def detect_face_emotion(image_path):

    try:
        image = cv2.imread(image_path)

        if image is None:
            return None

        results = detector.detect_emotions(image)

        if not results:
            return None

        emotions = results[0]["emotions"]

        detected_emotion = max(emotions, key=emotions.get)

        return detected_emotion

    except Exception as e:
        print("Face detection error:", e)
        return None