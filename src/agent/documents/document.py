from pathlib import Path


class Document:
    """Represents a document stored on disk."""

    def __init__(self, path: str | Path):
        self._path = Path(path)

    @property
    def path(self) -> Path:
        return self._path

    @property
    def name(self) -> str:
        return self._path.name

    def exists(self) -> bool:
        return self._path.exists()

    def load(self) -> str:
        return self._path.read_text(encoding="utf-8")

    def save(self, content: str) -> None:
        self._path.write_text(content, encoding="utf-8")