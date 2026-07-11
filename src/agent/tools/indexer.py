"""Utilities for extracting metadata from Python source files."""

import ast
from pathlib import Path

from agent.models.file_index import FileIndex


def index_file(path: str) -> FileIndex:
    """Extract metadata from a Python source file."""

    module = (
        Path(path)
        .with_suffix("")
        .as_posix()
        .replace("src/", "")
        .replace("/", ".")
    )

    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source)

    index = FileIndex(
        path=path,
        module=module,
    )

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            index.functions.append(node.name)

        elif isinstance(node, ast.ClassDef):
            index.classes.append(node.name)

        elif isinstance(node, ast.Import):
            for alias in node.names:
                index.imports.append(alias.name)

        elif isinstance(node, ast.ImportFrom):
            if node.module:
                index.imports.append(node.module)

    return index