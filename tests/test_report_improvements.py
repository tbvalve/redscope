"""Tests for improved report writer features."""

from __future__ import annotations

import json
from pathlib import Path

import pytest


from strix.report.writer import (
    render_vulnerability_md,
    write_executive_report,
    write_vulnerabilities,
)


@pytest.fixture
def tmp_run_dir(tmp_path: Path) -> Path:
    run_dir = tmp_path / "test-run"
    run_dir.mkdir()
    return run_dir


@pytest.fixture
def sample_vuln_report() -> dict:
    return {
        "id": "vuln-0001",
        "title": "SQL Injection in /api/users",
        "severity": "critical",
        "timestamp": "2025-01-01 00:00:00 UTC",
        "description": "The login endpoint is vulnerable to SQL injection.",
        "impact": "Full database compromise and data exfiltration.",
        "target": "https://example.com",
        "technical_analysis": "The `name` parameter is directly interpolated into a SQL query.",
        "poc_description": "1. Send a POST request to /api/login with `name=' OR 1=1--`.",
        "poc_script_code": "import requests\nrequests.post('https://example.com/api/login', data={'name': \"' OR 1=1--\"})",
        "remediation_steps": "Use parameterized queries for all database operations.",
        "evidence": "Response returned all users instead of an error.",
        "assumptions": "Requires a valid session cookie.",
        "fix_effort": "low",
        "endpoint": "/api/login",
        "method": "POST",
        "cwe": "CWE-89",
    }


class TestRenderVulnerabilityMd:
    def test_renders_title(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "# SQL Injection in /api/users" in result

    def test_renders_severity_badge(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "CRITICAL" in result

    def test_renders_low_severity_badge(self, sample_vuln_report: dict) -> None:
        report = {**sample_vuln_report, "severity": "low"}
        result = render_vulnerability_md(report)
        assert "LOW" in result

    def test_renders_medium_severity_badge(self, sample_vuln_report: dict) -> None:
        report = {**sample_vuln_report, "severity": "medium"}
        result = render_vulnerability_md(report)
        assert "MEDIUM" in result

    def test_renders_description(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "## Description" in result
        assert "SQL injection" in result

    def test_renders_evidence(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "## Evidence" in result

    def test_renders_impact(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "## Impact" in result

    def test_renders_poc(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "## Proof of Concept" in result

    def test_renders_remediation(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "## Remediation" in result

    def test_renders_cwe(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "CWE-89" in result

    def test_renders_endpoint(self, sample_vuln_report: dict) -> None:
        result = render_vulnerability_md(sample_vuln_report)
        assert "/api/login" in result

    def test_renders_code_locations(self, sample_vuln_report: dict) -> None:
        report = {
            **sample_vuln_report,
            "code_locations": [
                {
                    "file": "app/db/queries.py",
                    "start_line": 42,
                    "end_line": 44,
                    "snippet": 'query = f"SELECT * FROM users WHERE name = \'{name}\'"',
                    "label": "Unsafe SQL query",
                    "fix_before": 'query = f"SELECT * FROM users WHERE name = \'{name}\'"',
                    "fix_after": 'query = "SELECT * FROM users WHERE name = %s"\ncursor.execute(query, (name,))',
                }
            ],
        }
        result = render_vulnerability_md(report)
        assert "## Code Analysis" in result
        assert "app/db/queries.py" in result
        assert "Suggested Fix" in result


class TestWriteExecutiveReport:
    def test_creates_report_file(self, tmp_run_dir: Path) -> None:
        write_executive_report(tmp_run_dir, "# Test Report\n")
        report_path = tmp_run_dir / "penetration_test_report.md"
        assert report_path.exists()

    def test_includes_timestamp(self, tmp_run_dir: Path) -> None:
        write_executive_report(tmp_run_dir, "# Test Report\n")
        content = (tmp_run_dir / "penetration_test_report.md").read_text()
        assert "Generated:" in content

    def test_includes_severity_summary(self, tmp_run_dir: Path) -> None:
        vulns = [
            {"severity": "critical", "id": "v1"},
            {"severity": "critical", "id": "v2"},
            {"severity": "high", "id": "v3"},
            {"severity": "medium", "id": "v4"},
        ]
        write_executive_report(tmp_run_dir, "# Test Report\n", vulnerability_reports=vulns)
        content = (tmp_run_dir / "penetration_test_report.md").read_text()
        assert "Total Findings:** 4" in content
        assert "CRITICAL" in content
        assert "HIGH" in content
        assert "MEDIUM" in content

    def test_includes_warning_for_critical(self, tmp_run_dir: Path) -> None:
        vulns = [{"severity": "critical", "id": "v1"}]
        write_executive_report(tmp_run_dir, "# Test Report\n", vulnerability_reports=vulns)
        content = (tmp_run_dir / "penetration_test_report.md").read_text()
        assert "immediate attention" in content


class TestWriteVulnerabilities:
    def test_creates_vuln_dir(self, tmp_run_dir: Path, sample_vuln_report: dict) -> None:
        saved: set[str] = set()
        write_vulnerabilities(tmp_run_dir, [sample_vuln_report], saved)
        vuln_dir = tmp_run_dir / "vulnerabilities"
        assert vuln_dir.exists()

    def test_creates_vuln_md(self, tmp_run_dir: Path, sample_vuln_report: dict) -> None:
        saved: set[str] = set()
        write_vulnerabilities(tmp_run_dir, [sample_vuln_report], saved)
        md_path = tmp_run_dir / "vulnerabilities" / "vuln-0001.md"
        assert md_path.exists()
        content = md_path.read_text()
        assert "SQL Injection" in content

    def test_creates_csv(self, tmp_run_dir: Path, sample_vuln_report: dict) -> None:
        saved: set[str] = set()
        write_vulnerabilities(tmp_run_dir, [sample_vuln_report], saved)
        csv_path = tmp_run_dir / "vulnerabilities.csv"
        assert csv_path.exists()
        content = csv_path.read_text()
        assert "vuln-0001" in content

    def test_creates_json(self, tmp_run_dir: Path, sample_vuln_report: dict) -> None:
        saved: set[str] = set()
        write_vulnerabilities(tmp_run_dir, [sample_vuln_report], saved)
        json_path = tmp_run_dir / "vulnerabilities.json"
        assert json_path.exists()
        data = json.loads(json_path.read_text())
        assert len(data) == 1
        assert data[0]["id"] == "vuln-0001"

    def test_deduplicates(self, tmp_run_dir: Path, sample_vuln_report: dict) -> None:
        saved: set[str] = {"vuln-0001"}
        count = write_vulnerabilities(tmp_run_dir, [sample_vuln_report], saved)
        assert count == 0  # No new reports
