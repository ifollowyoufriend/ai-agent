from dataclasses import dataclass, field


@dataclass
class FileIndex:
    """Metadata extracted from a source file."""

    path: str
    module: str

    functions: list[str] = field(default_factory=list)
    classes: list[str] = field(default_factory=list)
    imports: list[str] = field(default_factory=list)