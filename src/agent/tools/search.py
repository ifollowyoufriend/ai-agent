from pathlib import Path


def find_files(root: str, pattern: str) -> list[str]:
    """Find files matching a glob pattern."""

    return sorted(
        str(path)
        for path in Path(root).rglob(pattern)
        if path.is_file()
    )