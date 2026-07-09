from dataclasses import dataclass
from typing import Any


@dataclass
class ToolResult:
    success: bool
    message: str
    data: Any = None