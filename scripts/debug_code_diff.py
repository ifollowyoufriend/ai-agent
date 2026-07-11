from agent.planner.prompt_builder import PromptBuilder
from agent.tools.code import read_file
from agent.tools.diff import create_diff
from agent.tools.llm import ask_model
from agent.tools.parser import extract_code

builder = PromptBuilder()

file_path = "src/agent/tools/inventory.py"

prompt = builder.build_prompt(
    task="Add a function named get_hostname() that returns the server hostname.",
    files=[file_path],
)

response = ask_model(prompt)

new_code = extract_code(response)

old_code = read_file(file_path)

diff = create_diff(
    old_code,
    new_code,
    from_file=file_path,
    to_file="AI Proposal",
)

print(diff)