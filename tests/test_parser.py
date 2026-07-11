from agent.tools.parser import extract_code


def test_extract_code_from_markdown():
    response = (
        "Here's the updated code.\n\n"
        "```python\n"
        'print("Hello")\n'
        "```\n\n"
        "Some explanation."
    )

    code = extract_code(response)

    assert code == 'print("Hello")'


def test_extract_code_without_markdown():
    response = 'print("Hello")'

    code = extract_code(response)

    assert code == 'print("Hello")'