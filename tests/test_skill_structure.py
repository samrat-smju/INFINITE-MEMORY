import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SkillStructureTests(unittest.TestCase):
    def test_validator_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_skill.py")],
            cwd=ROOT, capture_output=True, text=True, check=False
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_example_contains_required_fields(self):
        schema = json.loads((ROOT / "schemas" / "memory-record.schema.json").read_text())
        example = json.loads((ROOT / "examples" / "memory-record.example.json").read_text())
        for field in schema["required"]:
            self.assertIn(field, example)

    def test_skill_discloses_storage_requirement(self):
        content = (ROOT / "infinite-memory" / "SKILL.md").read_text().lower()
        self.assertIn("persistence", content)
        self.assertIn("no false persistence claims", content)


if __name__ == "__main__":
    unittest.main()
