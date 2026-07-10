from datetime import datetime

from rich import print

from agent.documents.document import Document
from agent.documents.markdown_editor import MarkdownEditor

DOCS = Document("docs/HomeLab.md")
EDITOR = MarkdownEditor()


def read_docs() -> None:
    """Read and display the homelab documentation."""

    if not DOCS.exists():
        print("[bold red]Documentation file not found.[/bold red]")
        return

    print(f"[bold cyan]===== {DOCS.name} =====[/bold cyan]\n")
    print(DOCS.load())


def append_log(message: str) -> None:
    """Append a timestamped entry to the maintenance log."""

    if not DOCS.exists():
        print("[bold red]Documentation file not found.[/bold red]")
        return

    text = DOCS.load()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    text += f"\n- [{timestamp}] {message}"

    DOCS.save(text)

    print(f"[green]Added maintenance log:[/green] {message}")


def update_section(heading: str, content: str) -> None:
    """Replace a Markdown section."""

    if not DOCS.exists():
        print("[bold red]Documentation file not found.[/bold red]")
        return

    updated = EDITOR.replace_section(
        text=DOCS.load(),
        heading=heading,
        content=content,
    )

    DOCS.save(updated)

    print(f"[green]Updated section:[/green] {heading}")