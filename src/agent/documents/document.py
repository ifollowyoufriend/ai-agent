from pathlib import Path


class Document:
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def load(self) -> str:
        return self.path.read_text(encoding="utf-8")

    def save(self, content: str) -> None:
        self.path.write_text(content, encoding="utf-8")