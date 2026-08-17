import unittest
import os
from app.disease_detection import detect_disease
from app.advisory import get_advisory

class TestDiseaseDetectionAndAdvisory(unittest.TestCase):

    def test_sugarcane_detection(self):
        res = detect_disease("data/sample_images/sugarcane_sample.jpg", crop_name="Sugarcane")
        self.assertIn("Sugarcane", res["disease"])
        self.assertEqual(res["crop"], "Sugarcane")
        self.assertGreaterEqual(res["confidence"], 80.0)

    def test_multicrop_crop_awareness(self):
        crops_to_test = [
            ("sugarcane", "Sugarcane", "Sugarcane Red Rot"),
            ("tomato", "Tomato", "Tomato Early Blight"),
            ("corn", "Corn (Maize)", "Corn Common Rust"),
            ("wheat", "Wheat", "Wheat Leaf Rust"),
            ("cotton", "Cotton", "Cotton Bacterial Blight"),
            ("apple", "Apple", "Apple Scab"),
            ("rice", "Rice", "Rice Leaf Blast"),
            ("healthy", "Sugarcane", "Healthy Sugarcane Crop")
        ]

        for fname_part, crop_name, expected_disease in crops_to_test:
            sample_path = os.path.join("data", "sample_images", f"{fname_part}_sample.jpg")
            res = detect_disease(sample_path, crop_name=crop_name)
            self.assertIn("disease", res)
            self.assertTrue(res["crop"].startswith(crop_name.split()[0]))

    def test_advisory_retrieval_sugarcane(self):
        advisory = get_advisory("Sugarcane Red Rot")
        self.assertEqual(advisory["disease_name"], "Sugarcane Red Rot")
        self.assertEqual(advisory["urgency"], "CRITICAL")
        self.assertGreater(len(advisory["immediate_actions"]), 0)
        self.assertGreater(len(advisory["treatment_recommendations"]), 0)
        self.assertGreater(len(advisory["preventive_measures"]), 0)

if __name__ == '__main__':
    unittest.main()
