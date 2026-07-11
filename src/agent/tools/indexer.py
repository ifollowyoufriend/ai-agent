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

    return FileIndex(
        path=path,
        module=module,
    )