import unittest
import os
from logger import update_train_log, update_predict_log, LOG_DIR

class LoggerTest(unittest.TestCase):
    def test_update_train_log(self):
        update_train_log("test_tag", ("2023-01-01", "2023-12-31"), 100.0, "000:00:01", "0.1", test=True)
        self.assertTrue(os.path.exists(os.path.join(LOG_DIR, "train-test.log")))

    def test_update_predict_log(self):
        update_predict_log("all", 5000.0, None, "2023-12", "000:00:01", "0.1", test=True)
        self.assertTrue(os.path.exists(os.path.join(LOG_DIR, "predict-test.log")))

if __name__ == '__main__':
    unittest.main()
