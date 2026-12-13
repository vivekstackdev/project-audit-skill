#!/usr/bin/env python3
"""Validate the project-audit-skill repository.

Checks:
  1. SKILL.md frontmatter (name/description) and that relative links resolve.
  2. tools/registry.json parses, ids are unique, required fields present.
  3. templates/findings.example.json matches the documented finding fields.
  4. Secret-pattern scan over repository text files (fixtures and this
     script itself are excluded so intentional test data does not trip it).
  5. All relative Markdown links in the repo resolve to real files.

Exit code 0 = valid, 1 = problems found (listed on stderr/stdout).
Stdlib only. No network access.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_NAME = "project-audit-skill"

REQUIRED_TOOL_FIELDS = [
    "id",
    "name",
    "category",
    "url",
    "license",
    "supported_os",
    "credentials_required",
    "network_required",
    "applicability",
    "output_format",
    "fallback",
]

REQUIRED_FINDING_FIELDS = [
    "id",
    "category",
    "severity",
    "confidence",
    "status",
    "title",
    "affected",
    "evidence",
    "root_cause",
    "impact",
    "standard_ref",
    "remediation",
    "verification",
]

SEVERITIES = {"critical", "high", "medium", "low", "informational"}
CONFIDENCES = {"high", "medium", "low"}
FINDING_STATUSES = {
    "verified",
    "potential",
    "false-positive",
    "already-implemented-verified",
    "fixed-verified",
    "partially-fixed",
    "blocked",
    "not-applicable",
    "not-tested",
}

# NOTE: this file is excluded from its own scan (see EXCLUDED_PREFIXES).
SECRET_PATTERNS = [
    re.compile(r"sk_live_[A-Za-z0-9]{16,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"AIza[0-9A-Za-z_\-]{30,}"),
]

EXCLUDED_DIR_NAMES = {".git", "node_modules", ".next", "dist", "__pycache__"}
EXCLUDED_PREFIXES = ("tests/fixtures/", "scripts/validate.py")
TEXT_SUFFIXES = {".md", ".json", ".py", ".sh", ".ps1", ".yml", ".yaml", ".txt"}


def parse_frontmatter(text: str) -> dict:
    """Parse simple `key: value` YAML frontmatter between --- fences."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    data = {}
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def iter_repo_files(root: Path = ROOT):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if any(part in EXCLUDED_DIR_NAMES for part in path.relative_to(root).parts):
            continue
        if rel.startswith(EXCLUDED_PREFIXES):
            continue
        yield path


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def find_broken_links(root: Path = ROOT) -> list[str]:
    errors = []
    for path in iter_repo_files(root):
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for target in LINK_RE.findall(text):
            target = target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part = target.split("#", 1)[0].split("?", 1)[0]
            if not file_part:
                continue
            resolved = (path.parent / file_part).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(root)}: broken link -> {target}")
    return errors


def find_secrets(root: Path = ROOT) -> list[str]:
    hits = []
    for path in iter_repo_files(root):
        if path.suffix not in TEXT_SUFFIXES and path.name not in {".gitignore"}:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                line_no = text[: match.start()].count("\n") + 1
                hits.append(f"{path.relative_to(root)}:{line_no}: possible secret ({pattern.pattern[:24]}...)")
    return hits


def validate_registry(root: Path = ROOT) -> list[str]:
    errors = []
    registry_path = root / "tools" / "registry.json"
    if not registry_path.exists():
        return ["tools/registry.json missing"]
    try:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"tools/registry.json is not valid JSON: {exc}"]
    tools = registry.get("tools")
    if not isinstance(tools, list) or not tools:
        return ["tools/registry.json: 'tools' must be a non-empty list"]
    seen = set()
    for index, tool in enumerate(tools):
        label = tool.get("id", f"index {index}")
        for field in REQUIRED_TOOL_FIELDS:
            if field not in tool or tool[field] in ("", None, []):
                errors.append(f"tools/registry.json [{label}]: missing/empty field '{field}'")
        tool_id = tool.get("id")
        if tool_id in seen:
            errors.append(f"tools/registry.json: duplicate tool id '{tool_id}'")
        seen.add(tool_id)
        url = str(tool.get("url", ""))
        if not url.startswith("https://"):
            errors.append(f"tools/registry.json [{label}]: url must start with https://")
    return errors


def validate_findings(root: Path = ROOT) -> list[str]:
    errors = []
    example_path = root / "templates" / "findings.example.json"
    if not example_path.exists():
        return ["templates/findings.example.json missing"]
    try:
        doc = json.loads(example_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"templates/findings.example.json is not valid JSON: {exc}"]
    findings = doc.get("findings")
    if not isinstance(findings, list) or not findings:
        return ["templates/findings.example.json: 'findings' must be a non-empty list"]
    ids = set()
    for finding in findings:
        fid = finding.get("id", "<no id>")
        for field in REQUIRED_FINDING_FIELDS:
            if field not in finding:
                errors.append(f"finding {fid}: missing field '{field}'")
        if fid in ids:
            errors.append(f"finding {fid}: duplicate id")
        ids.add(fid)
        if finding.get("severity") not in SEVERITIES:
            errors.append(f"finding {fid}: invalid severity {finding.get('severity')!r}")
        if finding.get("confidence") not in CONFIDENCES:
            errors.append(f"finding {fid}: invalid confidence {finding.get('confidence')!r}")
        if finding.get("status") not in FINDING_STATUSES:
            errors.append(f"finding {fid}: invalid status {finding.get('status')!r}")
    return errors


def validate_skill_md(root: Path = ROOT) -> list[str]:
    errors = []
    skill_path = root / "SKILL.md"
    if not skill_path.exists():
        return ["SKILL.md missing at repository root"]
    text = skill_path.read_text(encoding="utf-8", errors="ignore")
    meta = parse_frontmatter(text)
    if meta.get("name") != EXPECTED_NAME:
        errors.append(f"SKILL.md frontmatter name must be '{EXPECTED_NAME}', got {meta.get('name')!r}")
    if len(meta.get("description", "")) < 40:
        errors.append("SKILL.md frontmatter description missing or too short (<40 chars)")
    return errors


def main() -> int:
    errors = []
    errors += validate_skill_md()
    errors += validate_registry()
    errors += validate_findings()
    errors += find_broken_links()
    errors += find_secrets()
    if errors:
        print("VALIDATION FAILED:")
        for error in errors:
            print(f" - {error}")
        return 1
    print("Validation OK: SKILL.md, registry, findings example, links, secret scan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
