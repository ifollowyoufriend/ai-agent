"""Utilities for extracting metadata from Python source files."""

import ast
from pathlib import Path

from agent.models.file_index import FileIndex
from agent.models.project_index import ProjectIndex


def index_project(root: str) -> ProjectIndex:
    """Build an index of every Python source file in a project."""

    project = ProjectIndex()

    for path in sorted(Path(root).rglob("*.py")):
        project.add(index_file(str(path)))

    return project


def index_file(path: str) -> FileIndex:
    """Extract metadata from a Python source file."""

    module = _module_name(path)

    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source)

    index = FileIndex(
        path=path,
        module=module,
    )

    _parse_functions(tree, index)
    _parse_classes(tree, index)
    _parse_imports(tree, index)

    return index


def _module_name(path: str) -> str:
    """Convert a source file path into a Python module name."""

    file_path = Path(path).resolve()

    try:
        src_index = file_path.parts.index("src")
        relative = Path(*file_path.parts[src_index + 1 :])
    except ValueError:
        return file_path.stem

    return ".".join(relative.with_suffix("").parts)


def _parse_functions(tree: ast.AST, index: FileIndex) -> None:
    """Populate function names."""

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            index.functions.append(node.name)


def _parse_classes(tree: ast.AST, index: FileIndex) -> None:
    """Populate class names."""

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            index.classes.append(node.name)


def _parse_imports(tree: ast.AST, index: FileIndex) -> None:
    """Populate imported module names."""

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                index.imports.append(alias.name)

        elif isinstance(node, ast.ImportFrom):
            if node.module:
                index.imports.append(node.module)