from dataclasses import dataclass, field

from agent.models.file_index import FileIndex


@dataclass
class ProjectIndex:
    """Metadata for an indexed project."""

    files: dict[str, FileIndex] = field(default_factory=dict)

    def add(self, index: FileIndex) -> None:
        self.files[index.path] = index

    def get(self, path: str) -> FileIndex | None:
        return self.files.get(path)

    def all(self) -> list[FileIndex]:
        return list(self.files.values())