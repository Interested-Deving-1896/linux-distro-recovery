import json
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_repository_identity as audit


class RepositoryIdentityTests(unittest.TestCase):
    def test_policy_declares_canonical_and_legacy_identity(self):
        policy = audit.load_policy()
        self.assertEqual(
            policy["canonical"]["slug"],
            "Interested-Deving-1896/linux-distro-recovery",
        )
        self.assertEqual(
            policy["legacy"]["repository_slug"],
            "penguins-recovery",
        )

    def test_upstream_project_is_not_a_legacy_alias_for_this_repo(self):
        policy = audit.load_policy()
        upstream = [
            item for item in policy["approved_aliases"]
            if item["value"] == "penguins-eggs"
        ]
        self.assertEqual(len(upstream), 1)
        self.assertEqual(upstream[0]["kind"], "upstream-integration")

    def test_stale_repository_url_pattern_is_detected(self):
        policy = audit.load_policy()
        old = policy["disallowed_canonical_references"][0]
        self.assertIn("penguins-recovery", old)
        self.assertIn("linux-distro-recovery", policy["canonical"]["https_url"])


    def test_audit_detects_a_stale_canonical_repository_url(self):
        policy = audit.load_policy()
        old_url = policy["disallowed_canonical_references"][0]
        fake_file = audit.ROOT / "README.md"
        with patch.object(audit, "tracked_text_files", return_value=[
            (fake_file, f"See {old_url} for the old repository.")
        ]):
            findings = audit.find_disallowed_references(policy)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0][0], "README.md")

    def test_audit_allows_non_url_compatibility_names(self):
        policy = audit.load_policy()
        fake_file = audit.ROOT / "Makefile"
        with patch.object(audit, "tracked_text_files", return_value=[
            (fake_file, "install-cli penguins-recovery CLI")
        ]):
            findings = audit.find_disallowed_references(policy)
        self.assertEqual(findings, [])


    def test_legacy_inventory_classifies_cli_and_mirror_references(self):
        with patch.object(audit, "tracked_text_files", return_value=[
            (audit.ROOT / "Makefile", "install penguins-recovery CLI"),
            (audit.ROOT / "README.md", "OpenOS-Project-OSP/penguins-recovery"),
        ]):
            inventory = audit.find_legacy_references()
        classes = [item[2] for item in inventory]
        self.assertEqual(classes, ["cli-compatibility", "legacy-mirror-repository"])

    def test_canonical_slug_matches_owner_and_repository(self):
        policy = audit.load_policy()
        self.assertEqual(
            policy["canonical"]["slug"],
            f'{policy["canonical"]["owner"]}/{policy["canonical"]["repository"]}',
        )


if __name__ == "__main__":
    unittest.main()
