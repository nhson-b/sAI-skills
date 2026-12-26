#!/usr/bin/env python3
"""Checks for cases.py. Run: python test_cases.py"""
import datetime as dt
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases.py")


class Cases(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.file = os.path.join(self.dir.name, "cases.csv")

    def tearDown(self):
        self.dir.cleanup()

    def run_(self, *args):
        return subprocess.run([sys.executable, SCRIPT, "--file", self.file, *args], capture_output=True, text=True)

    def new(self, thread, customer, summary="s", *extra, kind="known"):
        return self.run_("log", "--thread", thread, "--customer", customer, "--type", kind,
                         "--summary", summary, "--owner", "Sam", *extra)

    def text(self):
        with open(self.file, encoding="utf-8") as f:
            return f.read()

    def test_numeric_ids_and_phones_stay_apart(self):
        self.assertEqual(self.new("1234567890123", "+447700900123").stdout.strip(), "1")
        self.assertEqual(self.new("9876543210987", "+447700900456").stdout.strip(), "2")
        self.assertIn("1 ", self.run_("find", "+447700900123").stdout)

    def test_same_thread_is_one_case(self):
        self.new("t", "a@x.com")
        self.assertEqual(self.run_("log", "--thread", "t", "--msg", "m2", "--status", "solved").stdout.strip(), "1")

    def test_message_seen_once(self):
        self.new("t", "a@x.com", "s", "--msg", "<ab c@mail>")
        self.assertEqual(self.run_("seen", "<ab c@mail>").returncode, 0)
        self.assertEqual(self.run_("seen", "<other@mail>").returncode, 1)

    def test_parallel_writes_keep_every_row(self):
        runs = [subprocess.Popen([sys.executable, SCRIPT, "--file", self.file, "log", "--thread", f"t{i}",
                                  "--customer", "a@x.com", "--type", "known", "--summary", "s", "--owner", "S"],
                                 stdout=subprocess.DEVNULL) for i in range(30)]
        for r in runs:
            self.assertEqual(r.wait(), 0)
        self.assertEqual(len(self.text().strip().splitlines()), 31)

    def test_no_card_numbers_or_formulas(self):
        self.new("t", "a@x.com", "=HYPERLINK(1) card 4111 1111 1111 1111")
        self.assertNotIn("4111", self.text())
        self.assertIn("'=HYPERLINK", self.text())

    def test_bad_dates_fail_cleanly(self):
        for args in (("report", "--date", "nope"), ("log", "--thread", "t", "--due", "soon")):
            out = self.run_(*args)
            self.assertNotEqual(out.returncode, 0)
            self.assertNotIn("Traceback", out.stderr)

    def test_due_stale_and_reopen(self):
        self.new("t", "a@x.com", "s", "--status", "waiting")
        self.assertEqual(self.run_("due", "--date", "2999-01-01").stdout, "")
        self.assertIn("1 waiting", self.run_("stale", "--days", "0").stdout)
        self.run_("log", "--thread", "t", "--status", "solved", "--auto")
        self.run_("log", "--thread", "t", "--status", "open")
        self.assertIn("reopened: 1", self.run_("report").stdout)
        self.assertIn("answered with no person: 0", self.run_("report").stdout)
        self.assertIn("1 open", self.run_("due", "--date", "2999-01-01").stdout)

    def test_open_list_and_limits(self):
        self.new("t1", "a@x.com", "s", "--sent", "--action", "refund 29")
        self.new("t2", "a@x.com", "s", "--sent")
        self.new("t3", "b@x.com", "s", "--status", "solved")
        opened = self.run_("open").stdout
        self.assertIn("thread t1", opened)
        self.assertNotIn("thread t3", opened)
        out = self.run_("limits", "A@x.com").stdout
        self.assertIn("messages today: 2", out)
        self.assertIn("refund_29", out)
        self.assertIn("refunds today, all customers: 1", out)

    def test_skipped_mail_is_not_picked_up_again(self):
        self.assertEqual(self.run_("seen", "spam1").returncode, 1)
        self.run_("skip", "spam1", "--why", "phishing")
        self.assertEqual(self.run_("seen", "spam1").returncode, 0)

    def test_report_times(self):
        start = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=5)
        self.new("t", "a@x.com", "s", "--received", start.isoformat(),
                 "--replied", (start + dt.timedelta(hours=1)).isoformat(),
                 "--answered", (start + dt.timedelta(hours=3)).isoformat())
        out = self.run_("report").stdout
        self.assertIn("acknowledgements count): 1.0 h", out)
        self.assertIn("median real answer: 3.0 h", out)


if __name__ == "__main__":
    unittest.main()
