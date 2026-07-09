import typer

from agent.tools.docs import read_docs

app = typer.Typer(help="Homelab AI Agent")


@app.command()
def docs():
    """Display the homelab documentation."""
    read_docs()


if __name__ == "__main__":
    app()