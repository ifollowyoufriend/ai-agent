from dataclasses import dataclass


@dataclass(slots=True)
class Task:
    """Represents a planner task."""

    name: str