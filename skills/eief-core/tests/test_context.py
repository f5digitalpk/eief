"""Exercise the shipped CLI and Markdown distribution with synthetic project data."""
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

CORE = Path(__file__).resolve().parents[1]
SCRIPTS = CORE / "scripts"
REV = "c" * 40
IDENTITY = ("--project", "shop", "--task", "cart-17", "--revision", REV)
PROFILES = "greenfield feature fix refactor migration performance review recovery handover".split()


def run(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)],
                          capture_output=True, timeout=10, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})


def packet(*args):
    return run("context.py", "packet", *args)


class ContextTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "checkpoint.json"
        self.previous = self.path.with_name("previous.json")
        self.today = datetime.now(timezone.utc).date()
        self.row = {"id": "H-1", "kind": "hold", "note": "Owner waits for restore evidence.",
                    "source": "decision/D-12@3"}
        self.state = {"schema": 1, "project": "shop", "task": "cart-17", "revision": REV,
                      "goal": "Repair cart.", "acceptance": "Repeated checkout preserves the cart.",
                      "authority_ref": "policy/P-3@1", "next_action": "Recheck job J-1.",
                      "reviewed_on": str(self.today), "review_by": str(self.today), "records": [self.row]}

    def save(self, path=None, **fields):
        (path or self.path).write_text(json.dumps({**self.state, **fields}), encoding="utf-8")

    def recall(self, *extra):
        return packet("--profile", "handover", "--checkpoint", self.path, *IDENTITY, *extra)

    def assert_rejected(self, result):
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(result.stdout, b"")
        self.assertNotIn(b"Traceback", result.stderr)

    def test_profiles_fit_default_ceiling(self):
        for profile in PROFILES:
            with self.subTest(profile=profile):
                result = packet("--profile", profile)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertLessEqual(len(result.stdout), 8192)
                self.assertIn(b"current project authority", result.stdout)

    def test_exact_sections_deduplicated_in_order(self):
        result = packet("--sections", "50,48-49,48")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(re.findall(rb"^## (\d+)\.", result.stdout, re.M), [b"48", b"49", b"50"])
        self.assertNotIn(b"## 51.", result.stdout)

    def test_register_rows_include_only_requested_and_canonical(self):
        result = packet("--rows", "V153,V100")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(re.findall(rb"^\| (V\d+) \|", result.stdout, re.M), [b"V017", b"V100", b"V153"])

    def test_invalid_selection_and_budget_fail_without_packet(self):
        for extra in [(), ("--sections", "0"), ("--sections", "2-1"), ("--sections", "154"),
                      ("--rows", "V999"), ("--sections", "48", "--max-bytes", "0"),
                      ("--profile", "fix", "--max-bytes", "131073")]:
            with self.subTest(args=extra):
                self.assert_rejected(packet(*extra))

    def test_exact_utf8_budget_includes_whole_checkpoint(self):
        self.save(goal="Réparer le panier.")
        original = self.recall()
        self.assertEqual(original.returncode, 0, original.stderr)
        self.assertIn("Réparer".encode(), original.stdout)
        self.assertIn(b'"id": "H-1"', original.stdout)
        size = len(original.stdout)
        self.assertEqual(self.recall("--max-bytes", size).stdout, original.stdout)
        self.assert_rejected(self.recall("--max-bytes", size - 1))

    def test_draft_exclusive_and_incomplete_until_reviewed(self):
        args = ("draft", self.path, *IDENTITY)
        self.assertEqual(run("context.py", *args).returncode, 0)
        self.assert_rejected(self.recall())
        self.path.write_text("original", encoding="utf-8")
        self.assert_rejected(run("context.py", *args))
        self.assertEqual(self.path.read_text(encoding="utf-8"), "original")
        if os.name == "posix":
            self.assertEqual(self.path.stat().st_mode & 0o077, 0)

    def test_wrong_scope_never_emits_payload(self):
        for field, value in [("project", "other"), ("task", "other"), ("revision", "d" * 40)]:
            self.save(**{field: value})
            self.assert_rejected(self.recall())
        self.save()
        self.assert_rejected(packet("--profile", "fix", "--checkpoint", self.path))
        self.assert_rejected(packet("--profile", "fix", *IDENTITY))

    def test_stale_and_future_checks(self):
        for values in [{"reviewed_on": str(self.today - timedelta(days=2)),
                        "review_by": str(self.today - timedelta(days=1))},
                       {"reviewed_on": str(self.today + timedelta(days=1))}, {"review_by": None}]:
            self.save(**values)
            self.assert_rejected(self.recall())

    def test_malformed_or_oversize_private_input(self):
        for contents in [b"{", b"x" * 12289, b'{"schema":1,"schema":1}', b"[]", b"\xff"]:
            self.path.write_bytes(contents)
            self.assert_rejected(self.recall())
        for values in [dict(schema=True), dict(unexpected="field"), dict(records=[self.row, self.row]),
                       dict(records=[{**self.row, "source": ""}]), dict(records=[{**self.row, "kind": []}]),
                       dict(records=[{**self.row, "id": str(n)} for n in range(33)])]:
            self.save(**values)
            self.assert_rejected(self.recall())

    def test_compaction_checks_each_open_kind(self):
        for kind in ("hold", "job", "failure", "unknown"):
            self.save(self.previous, records=[{**self.row, "kind": kind}])
            for records in ([], [{**self.row, "kind": "decision"}]):
                self.save(records=records)
                self.assert_rejected(self.recall("--previous", self.previous))
            self.save(records=[{**self.row, "kind": kind}])
            self.assertEqual(self.recall("--previous", self.previous).returncode, 0)

    def test_resolution_with_older_candidate_no_predecessor_content_leak(self):
        self.save(self.previous, revision="b" * 40, reviewed_on=str(self.today - timedelta(days=3)),
                  review_by=str(self.today - timedelta(days=1)), goal="OLD PRIVATE CONTEXT")
        for only in ({"note": "Owner confirmed the restore."}, {"source": "decision/D-12@4"}):
            self.save(records=[{**self.row, "kind": "resolved", **only}])
            self.assert_rejected(self.recall("--previous", self.previous))
        self.save(records=[{**self.row, "kind": "resolved", "note": "Owner confirmed the restore.",
                            "source": "decision/D-12@4"}])
        result = self.recall("--previous", self.previous)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn(b"OLD PRIVATE CONTEXT", result.stdout)
        self.assertIn(b"decision/D-12@4", result.stdout)
        self.save(self.previous, project="elsewhere")
        self.assert_rejected(self.recall("--previous", self.previous))
        self.assert_rejected(packet("--profile", "fix", "--previous", self.previous))

    def test_all_numbered_sections_reachable(self):
        result = packet("--sections", "1-153", "--max-bytes", 131072)
        self.assertEqual(result.returncode, 0, result.stderr)
        nums = re.findall(rb"^(?:## |\*\*)(\d+)\.", result.stdout, re.M)
        self.assertEqual(list(map(int, nums)), list(range(1, 154)))

    def test_full_export_reproduces_published_file(self):
        result = run("export.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, (CORE.parent / "portable/eief-core.md").read_bytes())
        self.assertEqual(result.stdout.count(b"# references/task-routing.md\n"), 1)

    def test_folder_and_module_exports(self):
        dest = Path(self.temp.name) / "export"
        result = run("export.py", "--folder", dest)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((dest / "eief-core/SKILL.md").read_bytes(), (CORE / "SKILL.md").read_bytes())
        for source in (CORE / "references").glob("*.md"):
            self.assertEqual((dest / "eief-core/references" / source.name).read_bytes(), source.read_bytes())
        result = run("export.py", "--modules", "3,17")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(b"Partial task packet", result.stdout)
        self.assertNotIn(b"## 153.", result.stdout)


if __name__ == "__main__":
    unittest.main()
