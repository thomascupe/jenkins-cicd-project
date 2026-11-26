import unittest
from app import greet


class TestApp(unittest.TestCase):

    def test_greet(self):
        self.assertEqual(
            greet("DevOps Engineer"),
            "Hello, DevOps Engineer! Welcome to Jenkins CI/CD."
        )

    def test_greet_with_name(self):
        self.assertEqual(
            greet("Amos"),
            "Hello, Amos! Welcome to Jenkins CI/CD."
        )


if __name__ == "__main__":
    unittest.main()