from pathlib import Path

from agent.tools.diff import create_diff


def read_file(path: str) -> str:
    """Read a UTF-8 text file."""

    return Path(path).read_text(encoding="utf-8")


def write_file(path: str, content: str) -> None:
    """Write a UTF-8 text file."""

    Path(path).write_text(content, encoding="utf-8")


def preview_change(path: str, new_content: str) -> str:
    """Preview a file change without saving it."""

    current = read_file(path)

    return create_diff(
        current,
        new_content,
        from_file=path,
        to_file=path,
    )