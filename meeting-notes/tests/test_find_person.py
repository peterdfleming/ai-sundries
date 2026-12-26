"""Run with: python3 -m unittest discover meeting-notes/tests. Everyone here is made up."""
import csv
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import find_person as fp

HEAD = ["CONVERSATION ID", "CONVERSATION TITLE", "FROM", "SENDER PROFILE URL", "TO",
        "RECIPIENT PROFILE URLS", "DATE", "SUBJECT", "CONTENT", "FOLDER"]
ME, LENA = "https://www.linkedin.com/in/me", "https://www.linkedin.com/in/lena-ortiz"


def msg(sender, surl, to, turl, date, text, folder="INBOX"):
    return ["1", "", sender, surl, to, turl, date, "", text, folder]


class LinkedIn(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.export = self.root / "export"
        self.write(self.export)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, folder):
        folder.mkdir()
        (folder / "Connections.csv").write_text(
            'Notes:\n"Some emails are missing, see settings"\n\n'
            "First Name,Last Name,URL,Email Address,Company,Position,Connected On\n"
            f"Lena,Ortíz,{LENA},,Bright Apps,Engineer,02 Mar 2024\n"
            "Sam,Reed,https://www.linkedin.com/in/sam-1,,One Co,Designer,01 Jan 2020\n"
            "Sam,Reed,https://www.linkedin.com/in/sam-2,,Two Co,Writer,01 Jan 2021\n", encoding="utf-8")
        with (folder / "messages.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(HEAD)
            w.writerow(msg("Robin", ME, "Lena Ortíz", LENA, "2026-05-02 10:00:00 UTC", "<p>Coffee,\nsoon &amp; often?</p>"))
            w.writerow(msg("Lena Ortíz", LENA, "Robin", ME, "2024-03-02 09:00:00 UTC", "Hello"))
            w.writerow(msg("Lena Ortíz", LENA, "Robin,Omar", ME + ",https://www.linkedin.com/in/omar", "2026-06-01 09:00:00 UTC", "GROUP"))
            w.writerow(msg("Lena Ortíz", LENA, "Robin", ME, "2026-06-02 09:00:00 UTC", "JUNK", "SPAM"))
            w.writerow(msg("Ana Poe", "https://www.linkedin.com/in/ana", "Robin", ME, "2026-01-01 09:00:00 UTC", "x" * 900))
            w.writerow(msg("Sam Reed", "https://www.linkedin.com/in/sam-2", "Robin", ME, "2026-01-01 09:00:00 UTC", "SECRET"))

    def test_finds_person_and_orders_messages(self):
        r = fp.linkedin("lena ortiz", self.export)
        self.assertEqual((r["matches"], r["person"]["company"], r["message_count"]), (1, "Bright Apps", 2))
        self.assertEqual([m["direction"] for m in r["latest_messages"]], ["from them", "from you"])
        self.assertEqual(r["latest_messages"][-1]["text"], "Coffee, soon & often?")
        self.assertEqual(r["first_message"], "2024-03-02")

    def test_skips_groups_and_spam(self):
        self.assertNotRegex(str(fp.linkedin("Lena", self.export)), "GROUP|JUNK")

    def test_same_name_asks_which_and_hides_messages(self):
        r = fp.linkedin("Sam Reed", self.export)
        self.assertEqual(len(r["which_one"]), 2)
        self.assertNotIn("SECRET", str(r))
        r = fp.linkedin("Sam Reed", self.export, url="http://linkedin.com/in/sam-2/")
        self.assertEqual((r["person"]["company"], r["message_count"]), ("Two Co", 1))

    def test_messages_from_someone_not_connected(self):
        r = fp.linkedin("Ana Poe", self.export)
        self.assertEqual(r["message_count"], 1)
        self.assertLessEqual(len(r["latest_messages"][0]["text"]), fp.MAX_CHARS + 3)

    def test_no_match_and_part_words(self):
        self.assertEqual(fp.linkedin("Le", self.export)["matches"], 0)
        self.assertEqual(fp.linkedin("Nobody Here", self.export)["matches"], 0)

    def test_picks_newest_export(self):
        self.write(self.root / "newer")
        for f in self.export.iterdir():
            os.utime(f, (1, 1))
        self.assertEqual(fp.linkedin("Lena", self.root)["export"], "newer")

    def test_changes_nothing(self):
        before = {f: f.read_bytes() for f in self.export.iterdir()}
        fp.linkedin("Lena", self.export)
        self.assertEqual(before, {f: f.read_bytes() for f in self.export.iterdir()})

    def test_missing_export(self):
        (self.root / "empty").mkdir()
        for bad in ("empty", "gone"):
            with self.assertRaises(SystemExit):
                fp.linkedin("Lena", self.root / bad)


if __name__ == "__main__":
    unittest.main()
