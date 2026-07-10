from dataclasses import dataclass


@dataclass(slots=True)
class SystemInfo:
    """Basic operating system information."""

    hostname: str
    uptime: str
    os_name: str
    kernel: str
    cpu_model: str
    total_memory: str
    disk_usage: str


@dataclass(slots=True)
class Inventory:
    """Represents the current state of a server."""

    system: SystemInfo