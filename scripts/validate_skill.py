#!/usr/bin/env python3
"""Validate the INFINITE MEMORY skill package."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "infinite-memory" / "SKILL.md"
SCHEMA = ROOT / "schemas" / "memory-record.schema.json"
EXAMPLE = ROOT / "examples" / "memory-record.example.json"
SECTIONS = (
    "Core principles",
    "Discover available persistence",
    "When to recall",
    "When to save",
    "Update and conflict resolution",
    "Privacy and safety",
    "Report honestly",
)


def fail(message):
    print("FAIL: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    if not SKILL.is_file():
        fail("Missing infinite-memory/SKILL.md")
    content = SKILL.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    parts = content.split("---", 2)
    if len(parts) != 3:
        fail("SKILL.md frontmatter is not closed")
    frontmatter = parts[1]
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", frontmatter)
    description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
    if not name or name.group(1) != "infinite-memory":
        fail("Frontmatter name must be infinite-memory")
    if not description or len(description.group(1).strip()) < 20:
        fail("Frontmatter description is missing or too short")
    headings = {
        re.sub(r"^\\d+\\.\\s*", "", line[3:].strip())
        for line in content.splitlines()
        if line.startswith("## ")
    }
    for section in SECTIONS:
        if section not in headings:
            fail("Missing section: " + section)
    try:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        example = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail("Invalid or missing JSON file: " + str(exc))
    required = set(schema.get("required", []))
    if not {"id", "content", "kind", "source", "status", "confidence"} <= required:
        fail("Schema is missing core required fields")
    if not required <= set(example):
        fail("Example does not contain all required schema fields")
    if example["kind"] not in {"fact", "preference", "decision", "lesson", "task_state"}:
        fail("Example kind is invalid")
    if example["status"] not in {"active", "superseded", "needs_verification"}:
        fail("Example status is invalid")
    if not isinstance(example["confidence"], (int, float)) or not 0 <= example["confidence"] <= 1:
        fail("Example confidence must be between zero and one")
    print("PASS: skill frontmatter and required sections")
    print("PASS: schema and example JSON")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
