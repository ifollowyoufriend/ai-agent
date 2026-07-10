import typer

from agent.tools.docs import (
    append_log,
    read_docs,
    update_section,
)

app = typer.Typer(help="Homelab AI Agent")


@app.command()
def docs():
    """Display the homelab documentation."""
    read_docs()


@app.command()
def append_log_command(message: str):
    """Append a maintenance log entry."""
    append_log(message)


@app.command()
def update_services():
    """Update the Services section."""

    update_section(
        heading="Services",
        content="""Docker
Traefik
Pi-hole""",
    )


if __name__ == "__main__":
    app()