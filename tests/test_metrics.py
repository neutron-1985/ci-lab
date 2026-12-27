import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from metrics import percentile, summary


class MetricsTest(unittest.TestCase):
    def test_percentile(self):
        self.assertEqual(percentile([10], 0.95), 10)
        self.assertEqual(percentile(list(range(1, 21)), 0.5), 10)
        self.assertEqual(percentile(list(range(1, 21)), 0.95), 19)

    def test_each_job_is_rounded_up(self):
        job = {"queue": 2, "work": 5, "end": 7}
        run = {"conclusion": "success", "attempt": 1, "jobs": [job] * 10}
        self.assertEqual(summary([run])["минут на запуск"], 10)
