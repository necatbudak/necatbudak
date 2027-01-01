import unittest
from timeline import EVENTS, timeline, to_utc


class TimelineTests(unittest.TestCase):
    def test_offsets(self):
        rows = timeline(EVENTS)
        self.assertEqual([r[2] for r in rows],
                         ["session opened", "report downloaded", "session revoked"])
        self.assertEqual((rows[2][0] - rows[1][0]).total_seconds(), 2)

    def test_missing_offset(self):
        with self.assertRaises(ValueError):
            to_utc("2026-04-12T09:00:04")

    def test_equal_instants_keep_input_order(self):
        events = [("2026-04-12T00:15:00+03:00", "web", "a"),
                  ("2026-04-11T21:15:00+00:00", "auth", "b")]
        rows = timeline(events)
        self.assertEqual(rows[0][0], rows[1][0])
        self.assertEqual([r[2] for r in rows], ["a", "b"])
