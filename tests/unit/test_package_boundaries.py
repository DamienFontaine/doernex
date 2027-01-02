import subprocess
import sys

import pytest

FOUNDATION_MODULES = (
    "doernex.domain",
    "doernex.application",
    "doernex.application.use_cases",
    "doernex.application.ports",
    "doernex.adapters",
    "doernex.adapters.inbound",
    "doernex.adapters.outbound",
    "doernex.core",
    "doernex.registry",
    "doernex.bootstrap",
)


@pytest.mark.parametrize("module", FOUNDATION_MODULES)
def test_foundation_subpackage_imports(module: str) -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            "import importlib, sys; importlib.import_module(sys.argv[1])",
            module,
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert result.returncode == 0, f"{module}: {result.stderr}"


def test_domain_does_not_load_adapters() -> None:
    script = """
import sys
import doernex.domain

loaded_adapters = [
    name
    for name in sys.modules
    if name == "doernex.adapters" or name.startswith("doernex.adapters.")
]
assert not loaded_adapters, loaded_adapters
"""
    result = subprocess.run(
        [sys.executable, "-I", "-c", script],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert result.returncode == 0, result.stderr
