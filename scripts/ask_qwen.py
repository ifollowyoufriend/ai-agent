from agent.tools.llm import ask_model

prompt = """
You are a senior Python engineer.

Reply with exactly one word:

READY
"""

print(ask_model(prompt))