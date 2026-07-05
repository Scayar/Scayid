"""CLI smoke tests."""

from typer.testing import CliRunner

from scayid.cli.app import app

runner = CliRunner()


def test_version_command() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert "Scayid v2" in result.stdout


def test_help_callback() -> None:
    result = runner.invoke(app, [])
    assert result.exit_code == 0
    assert "generate" in result.stdout


def test_doctor_command() -> None:
    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0
    assert "PASS" in result.stdout
