from agent.tools.search import find_files


def test_find_files(tmp_path):
    (tmp_path / "one.py").write_text("")
    (tmp_path / "two.py").write_text("")
    (tmp_path / "three.txt").write_text("")

    results = find_files(str(tmp_path), "*.py")

    assert len(results) == 2
    assert any(result.endswith("one.py") for result in results)
    assert any(result.endswith("two.py") for result in results)