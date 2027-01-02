import subprocess
import textwrap
from pathlib import Path

import pytest

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"


def test_ci_platform_matrix() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")

    assert "runs-on: ${{ matrix.os }}" in workflow
    assert "os: [ubuntu-latest, windows-latest]" in workflow


@pytest.mark.parametrize(
    "command",
    [
        "uv sync --locked",
        "uv run --locked ruff format --check .",
        "uv run --locked ruff check .",
        "uv run --locked mypy src",
        "uv run --locked pytest -q",
        "uv build",
    ],
)
def test_ci_required_commands(command: str) -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")
    commands = {
        line.strip().removeprefix("run: ")
        for line in workflow.splitlines()
        if line.strip().startswith("run: ")
    }

    assert command in commands


def test_ci_does_not_ignore_failures() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")

    assert "continue-on-error:" not in workflow
    assert "|| true" not in workflow
    assert "|| exit 0" not in workflow


@pytest.mark.parametrize(
    ("origin", "accepted"),
    [
        ("https://github.com/example/doernex.git", True),
        ("https://other.example/example/doernex.git", False),
        ("/local/doernex", False),
    ],
)
def test_ci_host_verification(
    monkeypatch: pytest.MonkeyPatch, origin: str, accepted: bool
) -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")
    step = workflow.split("      - name: Vérifier l’hébergement du dépôt\n", 1)[1]
    step = step.split("\n      - name:", 1)[0]
    script = textwrap.dedent(step.split("        run: |\n", 1)[1])

    monkeypatch.setenv("GITHUB_SERVER_URL", "https://github.com")
    monkeypatch.setattr(subprocess, "check_output", lambda *args, **kwargs: origin)

    if accepted:
        exec(script, {})
    else:
        with pytest.raises(SystemExit, match="L’origine du dépôt"):
            exec(script, {})
