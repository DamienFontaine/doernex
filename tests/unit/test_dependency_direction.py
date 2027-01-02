import ast
from importlib.util import resolve_name
from pathlib import Path

import pytest

SOURCE = Path(__file__).resolve().parents[2] / "src" / "doernex"

FORBIDDEN_DEPENDENCIES = {
    "domain": ("doernex.application", "doernex.adapters", "doernex.bootstrap"),
    "application": ("doernex.adapters", "doernex.bootstrap"),
}


def imported_names(source: str, package: str) -> set[str]:
    names: set[str] = set()

    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = resolve_name("." * node.level + (node.module or ""), package)
            else:
                base = node.module or ""

            if base:
                names.add(base)
                names.update(
                    f"{base}.{alias.name}" for alias in node.names if alias.name != "*"
                )

    return names


def forbidden_imports(source: str, package: str, forbidden: tuple[str, ...]) -> set[str]:
    return {
        name
        for name in imported_names(source, package)
        if any(name == prefix or name.startswith(prefix + ".") for prefix in forbidden)
    }


@pytest.mark.parametrize("component", FORBIDDEN_DEPENDENCIES)
def test_core_does_not_import_outer_components(component: str) -> None:
    directory = SOURCE / component
    assert (directory / "__init__.py").is_file()

    violations: list[str] = []
    for path in directory.rglob("*.py"):
        parts = path.relative_to(SOURCE.parent).with_suffix("").parts
        package_parts = parts[:-1]
        package = ".".join(package_parts)
        forbidden = forbidden_imports(
            path.read_text(encoding="utf-8"),
            package,
            FORBIDDEN_DEPENDENCIES[component],
        )
        violations.extend(f"{path}: {name}" for name in sorted(forbidden))

    assert not violations, "\n".join(violations)


@pytest.mark.parametrize(
    ("source", "package", "expected"),
    [
        ("import doernex.adapters", "doernex.domain", "doernex.adapters"),
        ("from doernex import bootstrap", "doernex.application", "doernex.bootstrap"),
        ("from .. import adapters", "doernex.domain", "doernex.adapters"),
        ("from ...bootstrap import item", "doernex.application.ports", "doernex.bootstrap"),
    ],
)
def test_dependency_check_detects_forbidden_imports(
    source: str, package: str, expected: str
) -> None:
    forbidden = ("doernex.adapters", "doernex.bootstrap")

    assert expected in forbidden_imports(source, package, forbidden)


def test_domain_cannot_import_application() -> None:
    assert forbidden_imports(
        "from doernex import application",
        "doernex.domain",
        FORBIDDEN_DEPENDENCIES["domain"],
    ) == {"doernex.application"}


@pytest.mark.parametrize(
    "source",
    [
        "import doernex.adapters_extra",
        "import doernex.bootstrap_extra",
    ],
)
def test_dependency_check_respects_package_boundaries(source: str) -> None:
    assert not forbidden_imports(
        source,
        "doernex.application",
        FORBIDDEN_DEPENDENCIES["application"],
    )
