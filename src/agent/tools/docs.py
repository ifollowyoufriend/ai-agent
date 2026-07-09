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
    def update_section(section: str, content: str) -> None:
    """Replace the contents of a Markdown section."""

    if not DOCS_FILE.exists():
        print("[bold red]Documentation file not found.[/bold red]")
        return

    text = DOCS_FILE.read_text(encoding="utf-8")

    heading = f"## {section}"

    if heading not in text:
        print(f"[bold red]Section '{section}' not found.[/bold red]")
        return

    before, after = text.split(heading, 1)

    lines = after.splitlines()

    new_after = [heading, "", content]

    for line in lines[1:]:
        if line.startswith("## "):
            new_after.append("")
            new_after.extend(lines[lines.index(line):])
            break

    new_text = before + "\n".join(new_after)

    DOCS_FILE.write_text(new_text, encoding="utf-8")

    print(f"[green]Updated section:[/green] {section}")