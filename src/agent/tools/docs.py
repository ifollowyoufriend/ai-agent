from datetime import datetime
from pathlib import Path

from rich import print

DOCS_FILE = Path("docs/HomeLab.md")


def read_docs() -> None:
    """Read and display the homelab documentation."""

    if not DOCS_FILE.exists():
        print("[bold red]Documentation file not found.[/bold red]")
        return

    print("[bold cyan]===== HomeLab Documentation =====[/bold cyan]\n")
    print(DOCS_FILE.read_text())


def append_log(message: str) -> None:
    """Append a timestamped entry to the maintenance log."""

    if not DOCS_FILE.exists():
        print("[bold red]Documentation file not found.[/bold red]")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    with DOCS_FILE.open("a", encoding="utf-8") as f:
        f.write(f"\n- [{timestamp}] {message}")

    print(f"[green]Added maintenance log:[/green] {message}")