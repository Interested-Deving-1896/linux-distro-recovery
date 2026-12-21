#!/usr/bin/env python3
"""Read-only, policy-driven audit of canonical and legacy repository identity."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "config" / "repository-identity.json"
TEXT_SUFFIXES = {
    ".md", ".txt", ".yml", ".yaml", ".json", ".toml", ".ini", ".cfg",
    ".sh", ".py", ".js", ".ts", ".tsx", ".jsx", ".cpp", ".h", ".hpp",
    ".c", ".desktop", ".service", ".conf", ".xml", ".html", ".qml",
    ".mk", ".yaml.in",
}
SKIP_DIRS = {".git", ".venv", "node_modules", "target", "dist", "build"}


def load_policy() -> dict:
    with POLICY_PATH.open(encoding="utf-8") as stream:
        policy = json.load(stream)
    canonical = policy["canonical"]
    expected = f'{canonical["owner"]}/{canonical["repository"]}'
    if canonical["slug"] != expected:
        raise ValueError("canonical slug does not match owner/repository")
    return policy


def tracked_text_files():
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {
            "Makefile", "Dockerfile", "Containerfile", "penguins-recovery"
        }:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        yield path, text


def find_disallowed_references(policy: dict) -> list[tuple[str, int, str]]:
    patterns = [
        re.compile(re.escape(value), re.IGNORECASE)
        for value in policy.get("disallowed_canonical_references", [])
    ]
    findings = []
    for path, text in tracked_text_files():
        # The policy necessarily contains the forbidden legacy URL patterns;
        # do not audit the policy file against its own rule definitions.
        if path.resolve() == POLICY_PATH.resolve():
            continue
        for number, line in enumerate(text.splitlines(), start=1):
            for pattern in patterns:
                if pattern.search(line):
                    findings.append((str(path.relative_to(ROOT)), number, line.strip()))
    return findings



def classify_legacy_reference(path: Path, line: str) -> str:
    relative = path.relative_to(ROOT).as_posix()
    lowered = line.lower()
    if relative == "config/repository-identity.json":
        return "identity-policy-definition"
    if "openos-project-osp/" in lowered or "openos-project-ecosystem-ooc/" in lowered:
        return "legacy-mirror-repository"
    if "/tmp/penguins-recovery-work" in lowered:
        return "temporary-work-path"
    if relative.startswith("bin/") or "install-cli" in lowered or "bindir" in lowered or " cli" in lowered:
        return "cli-compatibility"
    if relative.startswith("gui/") or relative.endswith(".desktop"):
        return "desktop-or-launcher-compatibility"
    if relative.startswith("docs/") or relative in {"README.md", "INTEGRATIONS.md"}:
        return "documentation-or-history"
    return "legacy-product-and-artifact-identity"


def find_legacy_references() -> list[tuple[str, int, str, str]]:
    """Return every text-file occurrence of the legacy name with a path-based class."""
    findings = []
    token = re.compile(r"penguins-recovery", re.IGNORECASE)
    for path, text in tracked_text_files():
        for number, line in enumerate(text.splitlines(), start=1):
            if token.search(line):
                findings.append((
                    str(path.relative_to(ROOT)),
                    number,
                    classify_legacy_reference(path, line),
                    line.strip(),
                ))
    return findings


def main() -> int:
    try:
        policy = load_policy()
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"identity policy error: {exc}", file=sys.stderr)
        return 2

    aliases = policy.get("approved_aliases", [])
    print(f'Canonical repository: {policy["canonical"]["slug"]}')
    print(f"Approved legacy aliases: {len(aliases)}")
    for alias in aliases:
        print(f'  - {alias["value"]} [{alias["kind"]}]')

    findings = find_disallowed_references(policy)
    if findings:
        print("Disallowed stale canonical repository references:")
        for path, number, line in findings:
            print(f"{path}:{number}: {line}")
        return 1

    legacy_inventory = find_legacy_references()
    print(f"Legacy-name inventory: {len(legacy_inventory)} occurrence(s)")
    for path, number, classification, line in legacy_inventory:
        print(f"  {classification}: {path}:{number}: {line}")

    print("No disallowed stale canonical repository URLs found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
