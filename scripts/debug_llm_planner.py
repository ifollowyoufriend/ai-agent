from agent.planner.planner import Planner

planner = Planner()

response = planner.execute(
    task="Explain how the inventory collection works.",
    files=[
        "src/agent/tools/inventory.py",
    ],
)

print(response)