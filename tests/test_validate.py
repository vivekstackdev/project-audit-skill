"""Tests for scripts/validate.py. Run: python -m unittest discover -s tests -v"""

import importlib.util
import json
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("validate", REPO / "scripts" / "validate.py")
validate = importlib.util.module_from_spec(spec)
sys.modules["validate"] = validate
spec.loader.exec_module(validate)


class FrontmatterTests(unittest.TestCase):
    def test_parses_name_and_description(self):
        text = '---\nname: project-audit-skill\ndescription: "Audit projects: stuff"\n---\nbody'
        meta = validate.parse_frontmatter(text)
        self.assertEqual(meta["name"], "project-audit-skill")
        self.assertEqual(meta["description"], "Audit projects: stuff")

    def test_no_frontmatter_returns_empty(self):
        self.assertEqual(validate.parse_frontmatter("# hello\n"), {})


class RegistryTests(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(validate.validate_registry(REPO), [])

    def test_registry_ids_unique(self):
        data = json.loads((REPO / "tools" / "registry.json").read_text(encoding="utf-8"))
        ids = [t["id"] for t in data["tools"]]
        self.assertEqual(len(ids), len(set(ids)))


class FindingsTests(unittest.TestCase):
    def test_example_findings_are_valid(self):
        self.assertEqual(validate.validate_findings(REPO), [])


class SecretScanTests(unittest.TestCase):
    def test_detects_obvious_live_key_pattern_in_text(self):
        # Build the pattern inputs dynamically so this test file itself
        # does not contain a literal secret-shaped string.
        fake = "sk_live_" + "A" * 20
        import re

        pattern = validate.SECRET_PATTERNS[0]
        self.assertIsNotNone(re.search(pattern, fake))

    def test_repo_scan_excludes_fixture(self):
        hits = validate.find_secrets(REPO)
        fixture_hits = [h for h in hits if "tests/fixtures" in h]
        self.assertEqual(fixture_hits, [])

    def test_repo_has_no_real_secret_patterns(self):
        self.assertEqual(validate.find_secrets(REPO), [])


class LinkTests(unittest.TestCase):
    def test_no_broken_relative_links(self):
        self.assertEqual(validate.find_broken_links(REPO), [])


class SkillMdTests(unittest.TestCase):
    def test_skill_frontmatter(self):
        self.assertEqual(validate.validate_skill_md(REPO), [])


if __name__ == "__main__":
    unittest.main()
