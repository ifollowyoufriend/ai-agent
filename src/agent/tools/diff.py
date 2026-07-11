from difflib import unified_diff


def create_diff(
    original: str,
    updated: str,
    from_file: str = "before",
    to_file: str = "after",
) -> str:
    """Create a unified diff between two strings."""

    return "".join(
        unified_diff(
            original.splitlines(keepends=True),
            updated.splitlines(keepends=True),
            fromfile=from_file,
            tofile=to_file,
        )
    )