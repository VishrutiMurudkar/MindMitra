def get_micro_solutions(emotion):

    solutions = {

        "stress":[
            "Try a 30-second deep breathing reset.",
            "Take a short 2-minute break and stretch your shoulders.",
            "Watch this quick calming technique: https://youtu.be/ZToicYcHIOU"
        ],

        "anxiety":[
            "Try the 5-4-3-2-1 grounding technique.",
            "Slowly inhale for 4 seconds and exhale for 6 seconds.",
            "Watch this anxiety relief exercise: https://youtu.be/odADwWzHR24"
        ],

        "sadness":[
            "Write one small positive thing that happened today.",
            "Step outside for a short walk.",
            "Watch this mood-lifting video: https://youtu.be/1ZYbU82GVz4"
        ],

        "anger":[
            "Pause and take 5 slow breaths.",
            "Relax your jaw and shoulders.",
            "Try this anger-release breathing: https://youtu.be/6p_yaNFSYao"
        ],

        "neutral":[
            "Take a short mindful breathing pause.",
            "Stretch your body for 1 minute.",
            "Drink a glass of water and relax."
        ]
    }

    return solutions.get(emotion, solutions["neutral"])