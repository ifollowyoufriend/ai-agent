from pathlib import Path

from agent.tools.indexer import index_file


def test_index_file_extracts_metadata(tmp_path: Path) -> None:
    source = tmp_path / "example.py"
    source.write_text(
        """
import os
from pathlib import Path


class Example:
    pass


def hello():
    return "hello"
""".strip(),
        encoding="utf-8",
    )

    index = index_file(str(source))

    assert index.path == str(source)
    assert index.module == "example"

    assert index.functions == ["hello"]
    assert index.classes == ["Example"]

    assert "os" in index.imports
    assert "pathlib" in index.imports