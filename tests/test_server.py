import unittest

from server import reply


class ReplyTest(unittest.TestCase):
    def test_root_has_version_and_summary(self):
        self.assertEqual(reply("/", "1.0.0"), (200, {"version": "1.0.0", "services": 2, "summary": "api=up db=down"}))

    def test_health(self):
        self.assertEqual(reply("/health", "1.0.0")[0], 200)

    def test_unknown_path(self):
        self.assertEqual(reply("/admin", "1.0.0")[0], 404)
