from agent.tools.docs import read_docs
from agent.tools.inventory import collect_inventory


class Planner:
    """Coordinates high-level tasks using the available tools."""

    def execute(self, task: str):
        """Execute a named task."""

        if task == "inventory":
            return collect_inventory()

        if task == "read_docs":
            return read_docs()

        if task == "update_docs":
            inventory = collect_inventory()
            docs = read_docs()

            return {
                "inventory": inventory,
                "docs": docs,
            }

        raise ValueError(f"Unknown task: {task}")