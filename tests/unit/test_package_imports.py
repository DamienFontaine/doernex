import importlib
import subprocess
import sys

import pytest

PACKAGES = (
    "doernex",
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


@pytest.mark.parametrize("name", PACKAGES)
def test_foundation_modules_are_packages(name: str) -> None:
    module = importlib.import_module(name)

    assert module.__spec__ is not None
    assert module.__spec__.submodule_search_locations is not None


@pytest.mark.parametrize("name", ["doernex.domain", "doernex.application"])
def test_core_imports_do_not_load_outer_components(name: str) -> None:
    script = """
import importlib
import sys

importlib.import_module(sys.argv[1])
forbidden = ("doernex.adapters", "doernex.bootstrap")
loaded = [
    module
    for module in sys.modules
    if any(module == prefix or module.startswith(prefix + ".") for prefix in forbidden)
]
assert not loaded, loaded
"""
    result = subprocess.run(
        [sys.executable, "-I", "-c", script, name],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
