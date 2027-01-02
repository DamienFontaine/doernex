from pathlib import Path

import pytest

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"


def test_ci_platform_matrix() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")

    assert "runs-on: ${{ matrix.os }}" in workflow
    assert "os: [ubuntu-latest, windows-latest]" in workflow


def test_ci_checks_host_before_sync() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")
    lines = [line.strip() for line in workflow.splitlines()]
    steps = [
        "uses: actions/checkout@v4",
        "uses: actions/setup-python@v5",
        "run: python scripts/identify_repository_host.py",
        "uses: astral-sh/setup-uv@v6",
        "run: uv sync --locked",
    ]

    for step in steps:
        assert lines.count(step) == 1, step

    positions = [lines.index(step) for step in steps]
    assert positions == sorted(positions)


@pytest.mark.parametrize(
    "command",
    [
        "python scripts/identify_repository_host.py",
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


def test_ci_runs_on_push_and_pull_request() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")

    assert "\non:\n  push:\n  pull_request:\n" in workflow


@pytest.mark.parametrize(
    "command",
    [
        "uv run --locked ruff format --check .",
        "uv run --locked ruff check .",
        "uv run --locked mypy src",
        "uv run --locked pytest -q",
        "uv build",
    ],
)
def test_ci_quality_checks_follow_locked_sync(command: str) -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")
    lines = [line.strip() for line in workflow.splitlines()]
    sync = "run: uv sync --locked"
    check = f"run: {command}"

    assert lines.count(sync) == 1
    assert lines.count(check) == 1
    assert lines.index(sync) < lines.index(check)
