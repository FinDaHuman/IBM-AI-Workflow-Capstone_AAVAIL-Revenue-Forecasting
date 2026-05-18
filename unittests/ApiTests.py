import unittest
import requests
import json
from app import app
from model import model_train

class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # train test model first
        model_train("data", test=True)
        cls.client = app.test_client()

    def test_predict(self):
        payload = {'country': 'all', 'year': 2023, 'month': 12, 'test': True}
        response = self.client.post('/predict', data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('y_pred', data)

    def test_train(self):
        payload = {'test': True}
        response = self.client.post('/train', data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
