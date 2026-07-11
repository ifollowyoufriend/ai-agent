import typer
from rich import print

from agent.planner.planner import Planner
from agent.tools.docs import (
    append_log,
    read_docs,
    update_section,
)
from agent.tools.ssh import run_command, test_connection
from agent.workspace.workspace import Workspace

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


@app.command()
def ssh_test():
    """Test the SSH connection."""

    hostname = test_connection()

    print("[green]Connected successfully![/green]")
    print(f"Hostname: {hostname}")


@app.command()
def uptime():
    """Show server uptime."""

    print(run_command("uptime"))


@app.command()
def inventory():
    """Collect server inventory."""

    planner = Planner()
    inv = planner.execute("inventory")

    print("[bold green]System[/bold green]")
    print("-----------------------")
    print(f"[bold cyan]Hostname:[/bold cyan] {inv.system.hostname}")
    print(f"[bold cyan]OS:[/bold cyan] {inv.system.os_name}")
    print(f"[bold cyan]Kernel:[/bold cyan] {inv.system.kernel}")
    print(f"[bold cyan]Uptime:[/bold cyan] {inv.system.uptime}")

    print()
    print("[bold green]Hardware[/bold green]")
    print("-----------------------")
    print(f"[bold cyan]CPU:[/bold cyan] {inv.system.cpu_model}")
    print(f"[bold cyan]Memory:[/bold cyan] {inv.system.total_memory}")

    print()
    print("[bold green]Storage[/bold green]")
    print("-----------------------")
    print(f"[bold cyan]/:[/bold cyan] {inv.system.disk_usage}")


@app.command()
def implement(task: str):
    """Generate an implementation proposal."""

    planner = Planner()
    workspace = Workspace()

    proposal = planner.execute(
        task=task,
        files=[
            "src/agent/tools/inventory.py",
        ],
    )

    print("\n[bold green]AI Proposal[/bold green]\n")
    print(proposal.diff)

    apply_changes = typer.confirm("\nApply changes?", default=False)

    if not apply_changes:
        print("[yellow]Cancelled.[/yellow]")
        raise typer.Exit()

    passed, output = workspace.apply_proposal(proposal)

    print("\n[bold]Test Output[/bold]")
    print(output)

    if passed:
        print("[bold green]✓ Tests passed. Changes kept.[/bold green]")
    else:
        print("[bold red]✗ Tests failed.[/bold red]")
        print("[bold yellow]Backup restored automatically.[/bold yellow]")