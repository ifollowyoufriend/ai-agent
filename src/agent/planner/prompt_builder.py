from pathlib import Path


class PromptBuilder:
    """Build prompts for the local coding model."""

    def _read_file(self, file_path: str) -> str:
        """Read a file and return its contents."""

        try:
            return Path(file_path).read_text(encoding="utf-8")
        except Exception:
            return "[Could not read file]"

    def build_prompt(
        self,
        task: str,
        files: list[str],
    ) -> str:
        prompt = f"""You are an expert Python software engineer working on an existing project.

Your goal is to complete the requested task by making the smallest correct change possible.

Requirements:

- Return ONLY the complete updated file.
- Do NOT include explanations.
- Do NOT include Markdown.
- Do NOT use code fences.
- Preserve the existing formatting.
- Preserve imports unless changes are required.
- Reuse existing functions whenever appropriate.
- Modify as little code as possible.

Task:
{task}

"""

        for file_path in files:
            prompt += f"""Current file: {file_path}

{self._read_file(file_path)}

"""

        return prompt