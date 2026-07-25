"""Tests for new vulnerability skills and scan modes."""

from __future__ import annotations

from pathlib import Path

import pytest


SKILLS_DIR = Path(__file__).resolve().parent.parent / "strix" / "skills"


class TestNewVulnerabilitySkills:
    """Verify that new vulnerability skills exist and have valid frontmatter."""

    NEW_SKILLS = [
        "cache_poisoning",
        "host_header_injection",
        "crlf_injection",
        "jwt_attacks",
        "oauth_attacks",
        "password_reset_attacks",
        "file_inclusion",
        "idor_attacks",
        "template_injection",
    ]

    @pytest.mark.parametrize("skill_name", NEW_SKILLS)
    def test_skill_file_exists(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "vulnerabilities" / f"{skill_name}.md"
        assert skill_path.exists(), f"Skill file missing: {skill_path}"

    @pytest.mark.parametrize("skill_name", NEW_SKILLS)
    def test_skill_has_frontmatter(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "vulnerabilities" / f"{skill_name}.md"
        content = skill_path.read_text(encoding="utf-8")
        assert content.startswith("---"), f"Skill {skill_name} missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, f"Skill {skill_name} has malformed frontmatter"
        fm = parts[1]
        assert "name:" in fm, f"Skill {skill_name} frontmatter missing 'name'"
        assert "description:" in fm, f"Skill {skill_name} frontmatter missing 'description'"

    @pytest.mark.parametrize("skill_name", NEW_SKILLS)
    def test_skill_has_content(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "vulnerabilities" / f"{skill_name}.md"
        content = skill_path.read_text(encoding="utf-8")
        # After frontmatter, should have substantial content
        body = content.split("---", 2)[2]
        assert len(body.strip()) > 500, f"Skill {skill_name} content too short"


class TestNewScanModes:
    """Verify new scan modes exist and have valid frontmatter."""

    NEW_MODES = ["recon_only", "aggressive"]

    @pytest.mark.parametrize("mode_name", NEW_MODES)
    def test_scan_mode_exists(self, mode_name: str) -> None:
        mode_path = SKILLS_DIR / "scan_modes" / f"{mode_name}.md"
        assert mode_path.exists(), f"Scan mode file missing: {mode_path}"

    @pytest.mark.parametrize("mode_name", NEW_MODES)
    def test_scan_mode_has_frontmatter(self, mode_name: str) -> None:
        mode_path = SKILLS_DIR / "scan_modes" / f"{mode_name}.md"
        content = mode_path.read_text(encoding="utf-8")
        assert content.startswith("---"), f"Scan mode {mode_name} missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, f"Scan mode {mode_name} has malformed frontmatter"
        fm = parts[1]
        assert "name:" in fm, f"Scan mode {mode_name} frontmatter missing 'name'"
        assert "description:" in fm, f"Scan mode {mode_name} frontmatter missing 'description'"


class TestNewReconSkills:
    """Verify new reconnaissance skills exist."""

    NEW_RECON = ["port_scanning", "api_discovery"]

    @pytest.mark.parametrize("skill_name", NEW_RECON)
    def test_recon_skill_exists(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "reconnaissance" / f"{skill_name}.md"
        assert skill_path.exists(), f"Recon skill file missing: {skill_path}"

    @pytest.mark.parametrize("skill_name", NEW_RECON)
    def test_recon_skill_has_frontmatter(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "reconnaissance" / f"{skill_name}.md"
        content = skill_path.read_text(encoding="utf-8")
        assert content.startswith("---"), f"Recon skill {skill_name} missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, f"Recon skill {skill_name} has malformed frontmatter"


class TestNewCloudSkills:
    """Verify new cloud skills exist."""

    def test_azure_skill_exists(self) -> None:
        skill_path = SKILLS_DIR / "cloud" / "azure.md"
        assert skill_path.exists(), "Azure skill file missing"

    def test_azure_skill_has_frontmatter(self) -> None:
        skill_path = SKILLS_DIR / "cloud" / "azure.md"
        content = skill_path.read_text(encoding="utf-8")
        assert content.startswith("---"), "Azure skill missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, "Azure skill has malformed frontmatter"


class TestNewFrameworkSkills:
    """Verify new framework skills exist."""

    NEW_FRAMEWORKS = ["fastapi", "express"]

    @pytest.mark.parametrize("skill_name", NEW_FRAMEWORKS)
    def test_framework_skill_exists(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "frameworks" / f"{skill_name}.md"
        assert skill_path.exists(), f"Framework skill file missing: {skill_path}"

    @pytest.mark.parametrize("skill_name", NEW_FRAMEWORKS)
    def test_framework_skill_has_frontmatter(self, skill_name: str) -> None:
        skill_path = SKILLS_DIR / "frameworks" / f"{skill_name}.md"
        content = skill_path.read_text(encoding="utf-8")
        assert content.startswith("---"), f"Framework skill {skill_name} missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, f"Framework skill {skill_name} has malformed frontmatter"
