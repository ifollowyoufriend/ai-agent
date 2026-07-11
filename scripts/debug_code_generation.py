from agent.planner.prompt_builder import PromptBuilder
from agent.tools.llm import ask_model

builder = PromptBuilder()

prompt = builder.build_prompt(
    task="Add a function named get_hostname() that returns the server hostname. Do not rewrite the whole file. Only return the updated code for inventory.py.",
    files=[
        "src/agent/tools/inventory.py",
    ],
)

response = ask_model(prompt)

print(response)