from agent.models.proposal import Proposal
from agent.planner.prompt_builder import PromptBuilder
from agent.tools.code import read_file
from agent.tools.diff import create_diff
from agent.tools.llm import ask_model
from agent.tools.parser import extract_code
from agent.workspace.workspace import Workspace


class Engineer:
    """Generates implementation proposals using the local LLM."""

    def __init__(self) -> None:
        self.workspace = Workspace()

    def propose(
        self,
        task: str,
        files: list[str],
    ) -> Proposal:
        builder = PromptBuilder()

        target_file = files[0]

        prompt = builder.build_prompt(
            task=task,
            files=files,
        )

        response = ask_model(prompt)

        generated_code = extract_code(response)

        original_code = read_file(target_file)

        diff = create_diff(
            original_code,
            generated_code,
            from_file=target_file,
            to_file="AI Proposal",
        )

        proposal = Proposal(
            target_file=target_file,
            prompt=prompt,
            response=response,
            generated_code=generated_code,
            diff=diff,
        )

        self.workspace.save_proposal(proposal)

        return proposal