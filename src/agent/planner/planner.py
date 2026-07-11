from agent.engine.engine import Engineer
from agent.planner.registry import TASKS
from agent.tools.code import read_file
from agent.tools.docs import read_docs
from agent.tools.inventory import collect_inventory
from agent.tools.search import (
    find_files,
    find_relevant_files,
)


class Planner:
    """Coordinates high-level tasks using the available tools."""

    def __init__(self):
        self.engine = Engineer()

    def execute(
        self,
        task: str,
    ):
        """Execute a built-in task."""

        if task == "update_docs":
            inventory = collect_inventory()
            docs = read_docs()

            return {
                "inventory": inventory,
                "docs": docs,
            }

        if task == "project_context":
            project_files = find_files(".", "*.py")

            return {
                "files": project_files,
                "contents": {
                    file: read_file(file)
                    for file in project_files
                },
            }

        if task in TASKS:
            return TASKS[task]()

        raise ValueError(f"Unknown task: {task}")

    def implement(
        self,
        task: str,
    ):
        """Generate an implementation proposal."""

        files = self._resolve_files(task)

        return self.engine.propose(
            task=task,
            files=files,
        )

    def _resolve_files(
        self,
        task: str,
    ) -> list[str]:
        """Resolve the files needed for a task."""

        return find_relevant_files(task)