import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

CHECKER = (
    Path(__file__).resolve().parents[1] / "skills/jem-maintenance/scripts/jem-check.py"
)


class CheckerTests(unittest.TestCase):
    def run_check(self, files, *args):
        with TemporaryDirectory(prefix="JEM space ") as folder:
            for name, body in files.items():
                path = Path(folder, name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, CHECKER, folder, *args], capture_output=True, text=True
            )
            self.assertEqual(
                files,
                {
                    str(p.relative_to(folder).as_posix()): p.read_text(encoding="utf-8")
                    for p in Path(folder).rglob("*.md")
                },
            )
            return result.returncode, result.stdout + result.stderr

    def test_shared_note(self):
        status, output = self.run_check(
            {
                "start.md": "[Apps](my%20apps.md#api)\n\n```md\n[example](missing.md)\n```",
                "my apps.md": "# Apps\n## API\n- Depends on: [DB](#db)\n## DB\n- Runs on: [Host](host.md)",
                "host.md": "[Home](start.md)",
                "history/old.md": "[old](gone.md)",
            },
            "--index",
            "start.md",
            "--skip-links",
            "history/old.md",
        )
        self.assertEqual(status, 0, output)
        self.assertIn("2 relationships, 0 errors, 0 warnings", output)

    def test_findings(self):
        status, output = self.run_check(
            {
                "index.md": "# A\n- Runs on: [B](b.md)\n- Runs on: [B](b.md)\n- Depends on: bad\n- Routes through: [bad](b.md#gone)\n- Stores on: [lost](lost.md)\n- Governed by: [self](index.md)",
                "b.md": "---\ninvalid: [\n---\n# B",
                "unlinked.md": "[self](unlinked.md)",
            }
        )
        self.assertEqual(status, 1, output)
        for finding in (
            "duplicate relationship",
            "invalid YAML",
            "missing heading",
            "missing note",
            "expected one typed",
            "points to itself",
            "no Markdown route",
        ):
            self.assertIn(finding, output)

    def test_missing_index(self):
        self.assertEqual(self.run_check({})[0], 2)
