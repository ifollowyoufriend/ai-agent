from pathlib import Path


def find_files(root: str, pattern: str) -> list[str]:
    """Find files matching a glob pattern."""

    return sorted(
        str(path)
        for path in Path(root).rglob(pattern)
        if path.is_file()
    )


def find_relevant_files(task: str) -> list[str]:
    """Return project files that are likely relevant to the task."""

    task = task.lower()

    candidates = find_files("src", "*.py")

    keywords = {
        word
        for word in (
            task.replace(",", " ")
            .replace(".", " ")
            .replace("-", " ")
            .replace("_", " ")
            .split()
        )
        if len(word) >= 3
    }

    matches = []

    for path in candidates:
        path_lower = path.lower()

        if any(keyword in path_lower for keyword in keywords):
            matches.append(path)

    if matches:
        return matches

    return [
        "src/agent/tools/inventory.py",
    ]