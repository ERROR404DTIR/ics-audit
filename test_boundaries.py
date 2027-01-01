import unittest

from main import audit


class BoundaryTests(unittest.TestCase):
    def test_markers_inside_text_are_not_boundaries(self):
        text = "SUMMARY:BEGIN:VCALENDAR\nDESCRIPTION:END:VCALENDAR\n"
        self.assertIn("missing VCALENDAR boundary", audit(text))

    def test_reversed_markers_are_not_a_calendar(self):
        self.assertTrue(audit("END:VCALENDAR\nBEGIN:VCALENDAR\n"))

    def test_accept_calendar_with_crlf_and_mixed_case_markers(self):
        self.assertEqual(audit("Begin:VCalendar\r\nVERSION:2.0\r\nEnd:VCalendar\r\n"), [])
