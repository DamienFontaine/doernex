import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def copy_project_files(destination: Path) -> None:
    for name in ("pyproject.toml", "uv.lock"):
        shutil.copy2(ROOT / name, destination / name)


def run_sync(project: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    uv = shutil.which("uv")
    assert uv is not None, "uv doit être disponible pour vérifier le verrouillage"
    return subprocess.run(
        [uv, "sync", "--locked", "--no-install-project", "--python", sys.executable, *extra],
        cwd=project,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )


def test_project_metadata_and_tools() -> None:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["project"]["name"] == "doernex"
    assert config["project"]["version"] == "0.0.0"
    assert config["project"]["requires-python"] == ">=3.12"
    assert config["build-system"]["build-backend"] == "uv_build"
    dev = config["dependency-groups"]["dev"]
    for name in ("ruff", "mypy", "pytest"):
        assert any(dependency.startswith(name + ">=") for dependency in dev)
    assert config["tool"]["ruff"]["target-version"] == "py312"
    assert config["tool"]["mypy"]["python_version"] == "3.12"
    assert config["tool"]["pytest"]["ini_options"]["testpaths"] == ["tests"]


def test_locked_sync_installs_tools_without_changing_lock(tmp_path: Path) -> None:
    copy_project_files(tmp_path)
    lock = tmp_path / "uv.lock"
    original = lock.read_bytes()
    result = run_sync(tmp_path)
    assert result.returncode == 0, result.stderr
    assert lock.read_bytes() == original
    python = tmp_path / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    for tool in ("ruff", "mypy", "pytest"):
        check = subprocess.run(
            [str(python), "-m", tool, "--version"],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        assert check.returncode == 0, check.stderr


def test_locked_sync_rejects_stale_lock(tmp_path: Path) -> None:
    copy_project_files(tmp_path)
    config = tmp_path / "pyproject.toml"
    text = config.read_text(encoding="utf-8")
    assert 'version = "0.0.0"' in text
    config.write_text(text.replace('version = "0.0.0"', 'version = "0.0.1"', 1), encoding="utf-8")
    lock = tmp_path / "uv.lock"
    original = lock.read_bytes()
    result = run_sync(tmp_path, "--offline")
    assert result.returncode != 0
    assert lock.read_bytes() == original
