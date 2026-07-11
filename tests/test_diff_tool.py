from agent.tools.diff import create_diff


def test_create_diff():
    before = "hello\nworld\n"
    after = "hello\nthere\n"

    diff = create_diff(before, after)

    assert "--- before" in diff
    assert "+++ after" in diff
    assert "-world" in diff
    assert "+there" in diff