import unittest

from main import audit


class FoldingTests(unittest.TestCase):
    def test_folded_uid_matches_single_line_uid(self):
        for whitespace in (" ", "\t"):
            with self.subTest(whitespace=whitespace):
                text = (
                    "BEGIN:VCALENDAR\r\nBEGIN:VEVENT\r\nUID:one-\r\n"
                    f"{whitespace}two\r\nDTSTART:20270101T100000Z\r\nEND:VEVENT\r\n"
                    "BEGIN:VEVENT\r\nUID:one-two\r\nDTSTART:20270102T100000Z\r\n"
                    "END:VEVENT\r\nEND:VCALENDAR\r\n"
                )
                self.assertEqual(audit(text), ["7: duplicate UID one-two"])

    def test_folded_description_does_not_define_a_start(self):
        text = ("BEGIN:VCALENDAR\nBEGIN:VEVENT\nDESCRIPTION:Example\n"
                " DTSTART:20270101T100000Z\nEND:VEVENT\nEND:VCALENDAR\n")
        self.assertEqual(audit(text), ["2: missing DTSTART"])
