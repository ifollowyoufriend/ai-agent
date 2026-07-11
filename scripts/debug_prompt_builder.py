from agent.planner.prompt_builder import PromptBuilder

builder = PromptBuilder()

prompt = builder.build_prompt(
    task="Add RAM usage to inventory.",
    files=[
        "src/agent/planner/planner.py",
        "src/agent/tools/inventory.py",
    ],
)

print(prompt)