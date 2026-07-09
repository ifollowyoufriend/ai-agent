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