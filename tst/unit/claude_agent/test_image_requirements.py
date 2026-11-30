"""The agent's Docker image installs only requirements-claude-agent.txt.

Every outside package the agent's code reaches (following its imports inside knowledge_agents)
must come from that file, directly or as a dependency of something listed there. Otherwise the
container dies on start with ModuleNotFoundError, as it did on 2026-11-30 when the catalog code
imported yaml.
"""

import ast
import re
import sys
from importlib import metadata
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
SRC = REPO / "src"
REQUIREMENTS = REPO / "requirements-claude-agent.txt"
# What the image runs: the API server, and the stand-alone tool server it starts.
ENTRY_MODULES = ["knowledge_agents.claude_agent.server", "knowledge_agents.claude_agent.tool_server"]
PACKAGE = "knowledge_agents"


def _module_file(module: str) -> Path | None:
    base = SRC.joinpath(*module.split("."))
    for candidate in (base.with_suffix(".py"), base / "__init__.py"):
        if candidate.is_file():
            return candidate
    return None


def _resolve_relative(module: str, is_package: bool, level: int, name: str | None) -> str:
    parts = module.split(".")
    if not is_package:
        parts = parts[:-1]
    if level > 1:
        parts = parts[: len(parts) - (level - 1)]
    return ".".join(parts + ([name] if name else []))


def _is_type_checking(test: ast.expr) -> bool:
    return (isinstance(test, ast.Name) and test.id == "TYPE_CHECKING") or (
        isinstance(test, ast.Attribute) and test.attr == "TYPE_CHECKING"
    )


def _catches_import_error(handlers: list[ast.ExceptHandler]) -> bool:
    for handler in handlers:
        names = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
        if any(isinstance(n, ast.Name) and n.id in ("ImportError", "ModuleNotFoundError") for n in names):
            return True
    return False


def _load_time_imports(body: list[ast.stmt]):
    """Import statements that run when the module loads: not inside functions, not under
    `if TYPE_CHECKING:`, and not optional ones wrapped in try/except ImportError."""
    for stmt in body:
        if isinstance(stmt, (ast.Import, ast.ImportFrom)):
            yield stmt
        elif isinstance(stmt, ast.If):
            if not _is_type_checking(stmt.test):
                yield from _load_time_imports(stmt.body)
            yield from _load_time_imports(stmt.orelse)
        elif isinstance(stmt, ast.Try):
            if not _catches_import_error(stmt.handlers):
                yield from _load_time_imports(stmt.body)
            yield from _load_time_imports(stmt.finalbody)
        elif isinstance(stmt, (ast.With, ast.ClassDef)):
            yield from _load_time_imports(stmt.body)


def _outside_imports() -> dict[str, set[str]]:
    """Top-level outside module -> the files of ours that import it."""
    seen: set[str] = set()
    todo = list(ENTRY_MODULES)
    found: dict[str, set[str]] = {}
    while todo:
        module = todo.pop()
        if module in seen:
            continue
        seen.add(module)
        path = _module_file(module)
        if path is None:
            continue
        is_package = path.name == "__init__.py"
        # Importing a submodule runs its parent packages' __init__ files too.
        parent = module.rpartition(".")[0]
        if parent:
            todo.append(parent)
        for node in _load_time_imports(ast.parse(path.read_text(), str(path)).body):
            targets: list[str] = []
            if isinstance(node, ast.Import):
                targets = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    base = _resolve_relative(module, is_package, node.level, node.module)
                    targets = [base] + [f"{base}.{alias.name}" for alias in node.names]
                elif node.module:
                    targets = [node.module] + [f"{node.module}.{alias.name}" for alias in node.names]
            for target in targets:
                top = target.split(".")[0]
                if top == PACKAGE:
                    todo.append(target)
                elif top not in sys.stdlib_module_names and top != "__future__":
                    found.setdefault(top, set()).add(str(path.relative_to(REPO)))
    return found


def _normalise(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _listed_distributions() -> set[str]:
    names = set()
    for line in REQUIREMENTS.read_text().splitlines():
        line = line.split("#")[0].strip()
        if line:
            names.add(_normalise(re.split(r"[<>=!~\[; ]", line, maxsplit=1)[0]))
    return names


def _with_dependencies(names: set[str]) -> set[str]:
    """The listed distributions plus everything they install, read from this environment."""
    result: set[str] = set()
    todo = list(names)
    while todo:
        name = todo.pop()
        if name in result:
            continue
        result.add(name)
        try:
            requires = metadata.requires(name) or []
        except metadata.PackageNotFoundError:
            continue
        for req in requires:
            if "extra ==" in req:
                continue
            todo.append(_normalise(re.split(r"[<>=!~\[; (]", req, maxsplit=1)[0]))
    return result


@pytest.mark.unit
def test_every_outside_import_is_installed_by_the_agent_requirements():
    module_to_dists = metadata.packages_distributions()
    installed_by_image = _with_dependencies(_listed_distributions())

    missing = []
    for module, files in sorted(_outside_imports().items()):
        dists = {_normalise(d) for d in module_to_dists.get(module, [])}
        if not dists:
            missing.append(f"{module} (not installed here either; imported by {', '.join(sorted(files))})")
        elif not dists & installed_by_image:
            missing.append(f"{module} from {'/'.join(sorted(dists))} (imported by {', '.join(sorted(files))})")

    assert not missing, (
        "The agent's image would not have these, so it would crash on start. "
        "Add each to requirements-claude-agent.txt:\n  " + "\n  ".join(missing)
    )
