import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "command",
    [
        "uv sync --locked",
        'uv run --locked python -c "import doernex"',
        "uv run --locked ruff format --check .",
        "uv run --locked ruff check .",
        "uv run --locked mypy src",
        "uv run --locked pytest -q",
        "uv build",
    ],
)
def test_readme_documented_commands(command: str) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    shell_blocks = re.findall(r"```sh\n(.*?)\n```", readme, flags=re.DOTALL)
    commands = {line.strip() for block in shell_blocks for line in block.splitlines()}

    assert command in commands


def test_readme_local_links_exist() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    targets = re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme)

    for target in targets:
        if "://" in target or target.startswith("#"):
            continue
        path = target.split("#", 1)[0]
        assert (ROOT / path).exists(), target


def test_devtool_activation_is_documented() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert "docs/devtool/project.toml" in readme
    assert ".devtool/project.toml" in readme
    assert "devtool project confirm-commands" in readme


def test_changelog_contains_project_version() -> None:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    version = config["project"]["version"]
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")

    assert f"## [{version}]" in changelog
    assert "### Ajouté" in changelog
    assert re.search(r"^- \S", changelog, flags=re.MULTILINE)


def test_readme_package_structure() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    tree = re.search(r"```text\nsrc/doernex/\n(.*?)\n```", readme, flags=re.DOTALL)
    assert tree is not None

    documented: set[Path] = set()
    parents: list[str] = []
    for line in tree.group(1).splitlines():
        match = re.match(r"((?:│   |    )*)(?:├── |└── )([a-z_]+)/", line)
        if match is None:
            continue
        depth = len(match.group(1)) // 4
        parents = parents[:depth] + [match.group(2)]
        documented.add(Path(*parents))

    package = ROOT / "src" / "doernex"
    actual = {
        path.parent.relative_to(package)
        for path in package.rglob("__init__.py")
        if path.parent != package
    }

    assert documented
    assert documented == actual
