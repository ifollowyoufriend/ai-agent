from unittest.mock import patch

from agent.tools.inventory import collect_inventory


@patch("agent.tools.inventory.run_command")
def test_collect_inventory(mock_run_command):
    """Inventory should be built from SSH command output."""

    def fake_run(command: str):
        responses = {
            "hostname": "nextserver",
            "uptime": "up 14 days",
            "source /etc/os-release && echo $PRETTY_NAME": "Ubuntu 24.04.4 LTS",
            "uname -r": "6.8.0-84-generic",
            'lscpu | grep "Model name" | cut -d: -f2 | xargs': "Intel(R) Core(TM) i5-8500 CPU @ 3.00GHz",
            "free -h | awk '/Mem:/ {print $2}'": "16Gi",
            "df -h / | awk 'NR==2 {print $5}'": "34%",
        }

        if command not in responses:
            raise AssertionError(f"Unexpected command: {command}")

        return responses[command]

    mock_run_command.side_effect = fake_run

    inventory = collect_inventory()

    assert inventory.system.hostname == "nextserver"
    assert inventory.system.uptime == "up 14 days"
    assert inventory.system.os_name == "Ubuntu 24.04.4 LTS"
    assert inventory.system.kernel == "6.8.0-84-generic"
    assert (
        inventory.system.cpu_model
        == "Intel(R) Core(TM) i5-8500 CPU @ 3.00GHz"
    )
    assert inventory.system.total_memory == "16Gi"
    assert inventory.system.disk_usage == "34%"