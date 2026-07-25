"""Tests for improved settings."""

from __future__ import annotations

import os

import pytest


from strix.config.settings import (
    LlmSettings,
    ReportingSettings,
    RuntimeSettings,
    ScanMode,
    Settings,
)


class TestLlmSettings:
    def test_default_timeout(self) -> None:
        settings = LlmSettings()
        assert settings.timeout == 300

    def test_default_reasoning_effort(self) -> None:
        settings = LlmSettings()
        assert settings.reasoning_effort == "high"

    def test_default_max_retries(self) -> None:
        settings = LlmSettings()
        assert settings.max_retries == 5

    def test_env_model(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("STRIX_LLM", "openai/gpt-4")
        settings = LlmSettings()
        assert settings.model == "openai/gpt-4"

    def test_env_api_key(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("LLM_API_KEY", "test-key")
        settings = LlmSettings()
        assert settings.api_key == "test-key"


class TestRuntimeSettings:
    def test_default_image(self) -> None:
        settings = RuntimeSettings()
        assert "strix-sandbox" in settings.image

    def test_default_backend(self) -> None:
        settings = RuntimeSettings()
        assert settings.backend == "docker"

    def test_default_max_local_copy(self) -> None:
        settings = RuntimeSettings()
        assert settings.max_local_copy_mb == 1024

    def test_default_sandbox_timeout(self) -> None:
        settings = RuntimeSettings()
        assert settings.sandbox_execution_timeout == 120

    def test_default_connect_timeout(self) -> None:
        settings = RuntimeSettings()
        assert settings.sandbox_connect_timeout == 10


class TestReportingSettings:
    def test_default_formats(self) -> None:
        settings = ReportingSettings()
        assert "json" in settings.formats
        assert "csv" in settings.formats
        assert "markdown" in settings.formats
        assert "sarif" in settings.formats

    def test_default_include_poc(self) -> None:
        settings = ReportingSettings()
        assert settings.include_poc_in_report is True


class TestSettings:
    def test_has_llm(self) -> None:
        settings = Settings()
        assert isinstance(settings.llm, LlmSettings)

    def test_has_runtime(self) -> None:
        settings = Settings()
        assert isinstance(settings.runtime, RuntimeSettings)

    def test_has_reporting(self) -> None:
        settings = Settings()
        assert isinstance(settings.reporting, ReportingSettings)

    def test_has_telemetry(self) -> None:
        settings = Settings()
        assert settings.telemetry.enabled is True

    def test_has_viewer(self) -> None:
        settings = Settings()
        assert isinstance(settings.viewer.app_url, str)
