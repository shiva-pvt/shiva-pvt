"""Integrity checks for the shiva-pvt profile repository."""

from pathlib import Path
import re
import unittest


class TestProfileRepository(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parent.parent
        self.readme = (self.root / "README.md").read_text(encoding="utf-8")

    def test_banner_svg_exists_and_valid(self) -> None:
        banner = self.root / "assets" / "banner.svg"
        self.assertTrue(banner.exists(), "assets/banner.svg must exist")
        content = banner.read_text(encoding="utf-8")
        self.assertIn("<svg", content)
        self.assertIn("@shiva-pvt", content)

    def test_all_featured_repos_linked(self) -> None:
        expected = [
            "aegis-community-dispatch",
            "civicaccess-wcag-auditor",
            "sentinel-llm-firewall",
            "ledgercore-idempotency",
            "veriflow-dag-orchestrator",
            "strata-zero-downtime-migrator",
            "chronos-slo-telemetry",
            "aether-sbom-guard",
            "nexus-protocol-bench",
            "kestrel-circuit-breaker",
            "merkleproof-audit-log",
            "vectorlite-semantic-index",
            "fluxgate-feature-flags",
            "quorum-raft-consensus",
        ]
        for repo in expected:
            self.assertIn(f"https://github.com/shiva-pvt/{repo}", self.readme)

    def test_mermaid_block_present(self) -> None:
        self.assertRegex(self.readme, re.compile(r"```mermaid\s+flowchart", re.MULTILINE))


if __name__ == "__main__":
    unittest.main()
