import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_locked_sync_installs_package(tmp_path: Path) -> None:
    uv = shutil.which("uv")
    assert uv is not None, "uv doit être disponible"

    for name in ("pyproject.toml", "uv.lock"):
        shutil.copy2(ROOT / name, tmp_path / name)

    shutil.copytree(
        ROOT / "src",
        tmp_path / "src",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )

    lock = tmp_path / "uv.lock"
    original_lock = lock.read_bytes()

    sync = subprocess.run(
        [uv, "sync", "--locked", "--python", sys.executable],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    assert sync.returncode == 0, sync.stderr
    assert lock.read_bytes() == original_lock

    imported = subprocess.run(
        [uv, "run", "--no-sync", "python", "-I", "-c", "import doernex"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert imported.returncode == 0, imported.stderr
