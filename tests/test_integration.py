import unittest

from app import app


class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "ok"})

    def test_sum_endpoint(self):
        response = self.client.get("/sum/2/3")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"result": 5})

    def test_unknown_endpoint(self):
        response = self.client.get("/unknown")
        self.assertEqual(response.status_code, 404)
