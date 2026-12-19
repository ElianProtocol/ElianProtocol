"""Verify every contribution is eaten only after the head reaches its cell."""
import datetime as dt
import unittest
import xml.etree.ElementTree as ET

from update_activity import render, PALETTE


class ActivityTest(unittest.TestCase):
    def check_calendar(self, counts):
        start = dt.date(2025, 1, 5)
        days = [
            {"date": (start + dt.timedelta(days=i)).isoformat(),
             "weekday": i % 7, "contributionCount": count}
            for i, count in enumerate(counts)
        ]
        calendar = {"weeks": [
            {"contributionDays": days[i:i+7]}
            for i in range(0, len(days), 7)
        ], "totalContributions": sum(counts)}
        ns = {"s": "http://www.w3.org/2000/svg"}
        root = ET.fromstring(render(calendar))
        transforms = root.findall(".//s:animateTransform", ns)
        head = transforms[-1]
        path = head.get("values").split(";")
        ticks = len(path) - 1
        self.assertTrue(all(t.get("dur") == head.get("dur") for t in transforms))
        hits = 0
        for rect in root.findall(".//s:rect[@class='day']", ns):
            animation = rect.find("s:animate", ns)
            if animation is None:
                continue
            hits += 1
            self.assertEqual(animation.get("dur"), head.get("dur"))
            x, y = (int(float(rect.get(k)) + 6.5) for k in ("x", "y"))
            arrival = path.index(f"{x} {y}")
            _, eat, restore, _ = map(float, animation.get("keyTimes").split(";"))
            self.assertGreaterEqual(eat * ticks, arrival)
            self.assertLess(eat * ticks - arrival, 0.05)
            self.assertGreater(restore, eat)
            self.assertEqual(animation.get("values").split(";")[1], PALETTE[0])
            self.assertEqual(animation.get("values").split(";")[2], rect.get("fill"))
        self.assertEqual(hits, sum(c > 0 for c in counts))

    def test_sparse(self):
        self.check_calendar([i % 19 + 1 if i % 29 == 0 else 0 for i in range(365)])

    def test_empty(self):
        self.check_calendar([0] * 365)

    def test_dense(self):
        self.check_calendar([i % 20 + 1 for i in range(371)])

    def test_partial_weeks(self):
        self.check_calendar([1, 0, 0, 0, 1, 0, 4, 2])


if __name__ == "__main__":
    unittest.main()
