from agent.planner.planner import Planner

planner = Planner()

proposal = planner.execute(
    task="Add a function named get_hostname() that returns the server hostname.",
    files=[
        "src/agent/tools/inventory.py",
    ],
)

print(proposal.diff)