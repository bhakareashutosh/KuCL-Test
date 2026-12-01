import unittest
from app import app


class FlaskAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "Running successfully")

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_about_endpoint(self):
        response = self.client.get("/about")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["version"], "1.0")


if __name__ == "__main__":
    unittest.main()
