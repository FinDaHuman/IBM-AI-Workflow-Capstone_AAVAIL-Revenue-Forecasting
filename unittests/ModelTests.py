import unittest
import os
from model import model_train, model_predict, MODEL_DIR

class ModelTest(unittest.TestCase):
    def test_01_train(self):
        result = model_train("data", test=True)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(os.path.join(MODEL_DIR, "sl-model-test.joblib")))

    def test_02_predict(self):
        result = model_predict("all", 2023, 12, test=True)
        self.assertIn('y_pred', result)
        self.assertIsInstance(result['y_pred'], float)

if __name__ == '__main__':
    unittest.main()
