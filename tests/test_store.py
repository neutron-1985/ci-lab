import unittest
from unittest.mock import patch

import store


class StoreTest(unittest.TestCase):
    def test_latest_reads_json(self):
        with patch.object(store, "query", return_value='{"api": "up"}'):
            self.assertEqual(store.latest(), {"api": "up"})

    def test_values_are_not_put_into_sql(self):
        with patch.object(store, "query") as query:
            store.save("api", "x'); DROP TABLE checks; --")
        self.assertNotIn("DROP", query.call_args.args[0])
