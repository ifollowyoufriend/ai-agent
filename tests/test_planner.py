from unittest.mock import patch

from agent.models.inventory import Inventory, SystemInfo
from agent.planner.planner import Planner


def test_inventory_task():
    planner = Planner()
    inventory = Inventory(
        system=SystemInfo(
            hostname="nextserver",
            os_name="Ubuntu",
            kernel="6.8.0",
            uptime="up 14 days",
            cpu_model="Intel",
            total_memory="16Gi",
            disk_usage="34%",
        )
    )

    with patch.dict("agent.planner.planner.TASKS", {"inventory": lambda: inventory}):
        result = planner.execute("inventory")

    assert result.system.hostname == "nextserver"


def test_unknown_task():
    planner = Planner()

    try:
        planner.execute("does_not_exist")
    except ValueError:
        return

    assert False, "Planner should raise ValueError for unknown tasks."
