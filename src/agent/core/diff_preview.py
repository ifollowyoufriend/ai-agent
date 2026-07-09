from difflib import unified_diff

from rich import print


def show_diff(old_text: str, new_text: str) -> None:
    """Display a unified diff between two versions of a document."""

    diff = unified_diff(
        old_text.splitlines(),
        new_text.splitlines(),
        fromfile="Current",
        tofile="Proposed",
        lineterm="",
    )

    print("\n".join(diff))