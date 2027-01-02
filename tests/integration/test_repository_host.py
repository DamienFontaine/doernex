import runpy
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "identify_repository_host.py"


@pytest.mark.parametrize(
    ("origin", "expected_code", "message"),
    [
        ("https://github.com/example/doernex.git", 0, "Plateforme confirmée : GitHub"),
        ("git@github.com:example/doernex.git", 0, "Plateforme confirmée : GitHub"),
        ("ssh://git@github.com/example/doernex.git", 0, "Plateforme confirmée : GitHub"),
        ("https://gitlab.example/doernex.git", 2, "Plateforme CI à déterminer"),
        ("/local/doernex", 2, "L’origine ne fournit aucun nom d’hôte"),
    ],
)
def test_repository_host_detection(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    origin: str,
    expected_code: int,
    message: str,
) -> None:
    def get_origin(*args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(["git"], 0, stdout=origin)

    monkeypatch.setattr(subprocess, "run", get_origin)
    main = runpy.run_path(str(SCRIPT))["main"]

    assert main() == expected_code
    output = capsys.readouterr()
    assert message in output.out + output.err


def test_repository_host_git_failure(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail_git(*args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(["git"], 128, stdout="", stderr="no origin")

    monkeypatch.setattr(subprocess, "run", fail_git)
    main = runpy.run_path(str(SCRIPT))["main"]

    assert main() == 2
    assert "Impossible de déterminer l’origine" in capsys.readouterr().err


def test_repository_host_git_unavailable(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def missing_git(*args: object, **kwargs: object) -> None:
        raise FileNotFoundError("git")

    monkeypatch.setattr(subprocess, "run", missing_git)
    main = runpy.run_path(str(SCRIPT))["main"]

    assert main() == 2
    assert "Git est introuvable" in capsys.readouterr().err
