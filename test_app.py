import unittest

from app import app


class TestApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_returns_200(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_health_returns_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.get_json(), {"status": "ok"})


if _name_ == "_main_":
    unittest.main()
