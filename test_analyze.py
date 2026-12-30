import unittest
from analyze import alerts


def event(minute, result="fail", user="ada", ip="192.0.2.8"):
    return dict(time_utc=f"2026-01-01T00:{minute:02d}:00", result=result, user=user, ip=ip)


class Checks(unittest.TestCase):
    def test_boundary_sort_and_reset(self):
        rows = [event(5,"success"),event(0),event(1),event(2),event(6,"success")]
        self.assertEqual(list(alerts(rows)), [("ada","192.0.2.8",3,"2026-01-01T00:05:00")])

    def test_expiry(self):
        self.assertFalse(list(alerts([event(0),event(1),event(2),event(6,"success")])))

    def test_separate_keys(self):
        rows = [event(0),event(1),event(2,user="ben"),event(3,ip="192.0.2.9"),event(4,"success")]
        self.assertFalse(list(alerts(rows)))
