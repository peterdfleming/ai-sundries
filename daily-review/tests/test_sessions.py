"""Checks that private sessions stay private. Uses made-up sessions in a temporary folder.

Run: python3 daily-review/tests/test_sessions.py
"""
import datetime as dt, json, os, subprocess, sys, tempfile, unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../skills/daily-review/scripts/sessions.py")
DAY = dt.date.today() - dt.timedelta(days=1)


class Sessions(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self.tmp.name)
        self.private = os.path.join(self.root, "My Team", "one on ones")
        self.work = os.path.join(self.root, "website")
        self.log = os.path.join(self.root, "log")
        self.claude = os.path.join(self.root, "claude")
        for p in (self.private, self.private + " archive", self.work, os.path.join(self.claude, "projects", "p")):
            os.makedirs(p)

    def tearDown(self):
        self.tmp.cleanup()

    def run_it(self, *args):
        r = subprocess.run([sys.executable, "-I", SCRIPT, *args], capture_output=True, text=True,
                           env={**os.environ, "CLAUDE_CONFIG_DIR": self.claude})
        return r.returncode, r.stdout + r.stderr

    def ready(self):
        code, out = self.run_it("setup", "--log", self.log, "--private", self.private)
        self.assertEqual(code, 0, out)

    def session(self, name, *msgs, day=DAY, extra=()):
        """msgs: (role, text, folder)"""
        noon = dt.datetime.combine(day, dt.time(12)).astimezone(dt.timezone.utc).isoformat().replace("+00:00", "Z")
        rows = [{"type": r, "timestamp": noon, "cwd": f, "message": {"content": t}} for r, t, f in msgs] + list(extra)
        with open(os.path.join(self.claude, "projects", "p", name + ".jsonl"), "w") as fh:
            fh.write("\n".join(json.dumps(r) for r in rows))

    def dates(self, day=DAY):
        return "--from", str(day), "--to", str(day)

    def assertHidden(self, name, word="SENSITIVE"):
        code, out = self.run_it("list")
        self.assertEqual(code, 0, out)
        self.assertNotIn(name, out)
        self.assertIn("Left out as private: 1", out)
        code, out = self.run_it("read", name, *self.dates())
        self.assertNotEqual(code, 0)
        self.assertNotIn(word, out)

    def test_reads_an_ordinary_session(self):
        self.ready()
        self.session("ok", ("user", "Fix the menu", self.work), ("assistant", "Done", self.work))
        self.assertIn("| ok | website |", self.run_it("list")[1])
        out = self.run_it("read", "ok", *self.dates())[1]
        self.assertIn("YOU] Fix the menu", out)
        self.assertIn("CLAUDE] Done", out)

    def test_private_folder(self):
        self.ready()
        self.session("secret", ("user", "SENSITIVE", self.private))
        self.assertHidden("secret")

    def test_folder_inside_private_folder(self):
        self.ready()
        self.session("secret", ("user", "SENSITIVE", os.path.join(self.private, "2026")))
        self.assertHidden("secret")

    def test_session_that_moved_into_private_folder(self):
        self.ready()
        self.session("secret", ("user", "SENSITIVE", self.work), ("user", "more", self.private))
        self.assertHidden("secret")

    def test_private_file_opened_from_elsewhere(self):
        self.ready()
        for path in (self.private + "/a.md", (self.private + "/a.md").replace(" ", "\\ "), self.private.upper()):
            tool = {"type": "assistant", "message": {"content": [{"type": "tool_use", "input": {"command": "cat " + path}}]}}
            self.session("secret", ("user", "SENSITIVE", self.work), extra=[tool])
            self.assertHidden("secret")

    def test_private_file_opened_with_a_relative_path(self):
        self.ready()
        for cwd, path in ((self.root, "My Team/one on ones/a.md"), (self.work, "../My\\ Team/one\\ on\\ ones/a.md")):
            tool = {"type": "assistant", "message": {"content": [{"type": "tool_use", "input": {"command": "cat " + path}}]}}
            self.session("secret", ("user", "SENSITIVE", cwd), extra=[tool])
            self.assertHidden("secret")

    def test_similar_folder_names(self):
        self.ready()
        self.session("team", ("user", "hello", self.private + "2"))
        self.assertIn("| team |", self.run_it("list")[1])

    def test_no_settings_means_no_reading(self):
        self.session("ok", ("user", "SENSITIVE", self.work))
        for text in (None, "not json", '{"log": "/x"}', '{"log": "/x", "private": "abc"}', '{"log": "/x", "private": ["abc"]}'):
            if text:
                with open(os.path.join(self.claude, "daily-review.json"), "w") as f:
                    f.write(text)
            for cmd in (("list",), ("read", "ok", *self.dates())):
                code, out = self.run_it(*cmd)
                self.assertNotEqual(code, 0)
                self.assertNotIn("SENSITIVE", out)

    def test_misspelled_private_folder_is_refused(self):
        code, out = self.run_it("setup", "--log", self.log, "--private", self.private + "x")
        self.assertNotEqual(code, 0)
        self.assertFalse(os.path.exists(os.path.join(self.claude, "daily-review.json")))

    def test_must_answer_the_private_question(self):
        self.assertNotEqual(self.run_it("setup", "--log", self.log)[0], 0)

    def test_only_the_days_asked_for(self):
        self.ready()
        self.session("old", ("user", "last week", self.work), day=DAY - dt.timedelta(days=6))
        self.assertIn("No sessions found", self.run_it("list")[1])

    def test_picks_up_after_the_last_log(self):
        self.ready()
        with open(os.path.join(self.log, f"{DAY - dt.timedelta(days=3)}.md"), "w"):
            pass
        self.assertIn(f"Reviewing {DAY - dt.timedelta(days=2)} ", self.run_it("list")[1])
        with open(os.path.join(self.log, f"{DAY}.md"), "w"):
            pass
        self.assertIn("already reviewed", self.run_it("list")[1])

    def test_hides_keys_and_background_text(self):
        self.ready()
        key = "ghp_" + "a1B2" * 9
        self.session("ok", ("user", f"use {key} password=hunter2 <system-reminder>NOISE</system-reminder>", self.work))
        out = self.run_it("read", "ok", *self.dates())[1]
        for s in (key, "hunter2", "NOISE"):
            self.assertNotIn(s, out)

    def test_marks_notes(self):
        self.ready()
        self.session("ok", ("user", "Note for daily review: small steps win", self.work))
        self.assertIn("| yes |", self.run_it("list")[1])
        self.assertIn("YOU NOTE]", self.run_it("read", "ok", *self.dates())[1])

    def test_id_cannot_be_a_path(self):
        self.ready()
        self.assertIn("isn't a session ID", self.run_it("read", "../../x", *self.dates())[1])


if __name__ == "__main__":
    unittest.main()
