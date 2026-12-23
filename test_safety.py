import unittest
from crisis_detector import detect_crisis
from music_therapy import recommend_music
import app as mindmitra_app

class MindMitraSafetyTests(unittest.TestCase):
    def setUp(self):
        self.client = mindmitra_app.app.test_client()

    def test_crisis_detection_catches_distress(self):
        self.assertTrue(detect_crisis("I want to end my life"))
        self.assertTrue(detect_crisis("I feel suicidal tonight"))
        self.assertTrue(detect_crisis("thinking about self-harm"))

    def test_crisis_detection_ignores_normal_text(self):
        self.assertFalse(detect_crisis("I am stressed about my math exam"))
        self.assertFalse(detect_crisis("Feeling happy and calm today!"))
        self.assertFalse(detect_crisis(""))

    def test_music_therapy_always_returns_tracks(self):
        for emotion in ["stress", "anxiety", "sadness", "happy", "angry", "neutral", "unknown"]:
            tracks = recommend_music(emotion)
            self.assertIsInstance(tracks, list)
            self.assertGreater(len(tracks), 0, f"No tracks for {emotion}")

    def test_therapists_endpoint(self):
        r = self.client.get("/therapists")
        self.assertEqual(r.status_code, 200)
        data = r.get_json()
        items = data.get("therapists", data) if isinstance(data, dict) else data
        self.assertIsInstance(items, list)
        self.assertGreaterEqual(len(items), 1)

    def test_model_info_endpoint(self):
        r = self.client.get("/api/model_info")
        self.assertEqual(r.status_code, 200)
        self.assertIn("privacy", r.get_json())

    def test_community_blocks_crisis_post(self):
        r = self.client.post("/community_post", json={"message": "I want to kill myself"})
        self.assertEqual(r.status_code, 200)
        body = r.get_json()
        self.assertTrue(body.get("crisis"))
        self.assertIn("14416", body.get("message", ""))

if __name__ == "__main__":
    unittest.main()
