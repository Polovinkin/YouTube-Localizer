import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from vagabondity_youtube_localizer.usage import GoogleUsageTracker


class GoogleUsageTrackerTests(unittest.TestCase):
    def test_reserves_google_characters_for_the_current_month(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            tracker = GoogleUsageTracker(Path(temp_dir) / "usage.json")
            tracker.record_google_characters(123)
            tracker.record_google_characters(45)

            usage = tracker.get_google_usage()

        self.assertEqual(usage["used"], 168)
        self.assertEqual(usage["remaining"], 489_832)

    def test_current_period_uses_pacific_time_month_boundary(self):
        before_reset_utc = datetime(2026, 12, 1, 7, 59, tzinfo=timezone.utc)
        at_reset_utc = datetime(2026, 12, 1, 8, 0, tzinfo=timezone.utc)

        self.assertEqual(GoogleUsageTracker._current_period(before_reset_utc), "2026-11")
        self.assertEqual(GoogleUsageTracker._current_period(at_reset_utc), "2026-12")


if __name__ == "__main__":
    unittest.main()
