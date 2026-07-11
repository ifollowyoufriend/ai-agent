from pathlib import Path

from agent.planner.prompt_builder import PromptBuilder


def test_build_prompt_includes_file_contents(tmp_path):
    test_file = tmp_path / "example.py"
    test_file.write_text("print('Hello, world!')")

    builder = PromptBuilder()

    prompt = builder.build_prompt(
        task="Test task",
        files=[str(test_file)],
    )

    assert "Test task" in prompt
    assert "print('Hello, world!')" in prompt
    assert str(test_file) in prompt