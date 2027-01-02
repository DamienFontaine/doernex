import importlib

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
