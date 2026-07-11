from agent.models.inventory import Inventory, SystemInfo
import socket
import subprocess

from agent.tools.ssh import run_command


def _run_inventory_command(command: str) -> str:
    """Run inventory commands remotely when configured, otherwise locally."""

    try:
        return run_command(command)
    except KeyError:
        pass

    if command == "hostname":
        return socket.gethostname()

    return subprocess.run(
        command,
        shell=True,
        check=True,
        capture_output=True,
        text=True,
        executable="/bin/bash",
    ).stdout.strip()


def collect_inventory() -> Inventory:
    """Collect inventory information from the configured server."""

    hostname = _run_inventory_command("hostname")
    uptime = _run_inventory_command("uptime")
    os_name = _run_inventory_command(
        "source /etc/os-release && echo $PRETTY_NAME"
    )
    kernel = _run_inventory_command("uname -r")

    cpu_model = _run_inventory_command(
        'lscpu | grep "Model name" | cut -d: -f2 | xargs'
    )
    total_memory = _run_inventory_command(
        "free -h | awk '/Mem:/ {print $2}'"
    )
    disk_usage = _run_inventory_command(
        "df -h / | awk 'NR==2 {print $5}'"
    )

    return Inventory(
        system=SystemInfo(
            hostname=hostname,
            uptime=uptime,
            os_name=os_name,
            kernel=kernel,
            cpu_model=cpu_model,
            total_memory=total_memory,
            disk_usage=disk_usage,
        )
    )


def get_hostname() -> str:
    """Return the server hostname."""
    return _run_inventory_command("hostname")