import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_built_wheel_installs_in_isolated_environment(tmp_path: Path) -> None:
    uv = shutil.which("uv")
    assert uv is not None, "uv doit être disponible pour construire la distribution"

    dist = tmp_path / "dist"
    build = subprocess.run(
        [uv, "build", "--wheel", "--out-dir", str(dist)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    assert build.returncode == 0, build.stderr

    wheels = list(dist.glob("*.whl"))
    assert len(wheels) == 1, wheels

    environment = tmp_path / "venv"
    create = subprocess.run(
        [uv, "venv", "--python", sys.executable, str(environment)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert create.returncode == 0, create.stderr

    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    install = subprocess.run(
        [uv, "pip", "install", "--python", str(python), "--no-deps", str(wheels[0])],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert install.returncode == 0, install.stderr

    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    script = """
import importlib.metadata
import sys
from pathlib import Path

import doernex

assert Path(doernex.__file__).resolve().is_relative_to(Path(sys.prefix).resolve())
assert importlib.metadata.version("doernex") == sys.argv[1]
"""
    imported = subprocess.run(
        [str(python), "-I", "-c", script, config["project"]["version"]],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert imported.returncode == 0, imported.stderr
