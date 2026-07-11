from agent.models.inventory import Inventory, SystemInfo
from agent.tools.ssh import run_command


def collect_inventory() -> Inventory:
    """Collect inventory information from the remote server."""

    hostname = run_command("hostname")
    uptime = run_command("uptime")
    os_name = run_command(
        "source /etc/os-release && echo $PRETTY_NAME"
    )
    kernel = run_command("uname -r")

    cpu_model = run_command(
        'lscpu | grep "Model name" | cut -d: -f2 | xargs'
    )
    total_memory = run_command(
        "free -h | awk '/Mem:/ {print $2}'"
    )
    disk_usage = run_command(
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
    return run_command("hostname")