def detect_face_emotion(image_path):
    try:
        import cv2
        from fer import FER
        detector = FER(mtcnn=False)
        img = cv2.imread(image_path)
        if img is None:
            return 'neutral'
        res = detector.detect_emotions(img)
        if not res:
            return 'neutral'
        emotions = res[0].get('emotions', {})
        return max(emotions, key=emotions.get) if emotions else 'neutral'
    except Exception:
        return 'neutral'
