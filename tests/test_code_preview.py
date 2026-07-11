from agent.tools.code import preview_change, write_file


def test_preview_change(tmp_path):
    file = tmp_path / "example.py"

    write_file(str(file), "print('hello')\n")

    diff = preview_change(
        str(file),
        "print('goodbye')\n",
    )

    assert "-print('hello')" in diff
    assert "+print('goodbye')" in diff