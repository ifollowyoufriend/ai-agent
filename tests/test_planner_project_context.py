from unittest.mock import patch

from agent.planner.planner import Planner


@patch("agent.planner.planner.read_file")
@patch("agent.planner.planner.find_files")
def test_project_context(mock_find_files, mock_read_file):
    mock_find_files.return_value = [
        "main.py",
        "tools.py",
    ]

    mock_read_file.return_value = "print('hello')"

    planner = Planner()

    result = planner.execute("project_context")

    assert len(result["files"]) == 2
    assert "main.py" in result["contents"]
    assert "tools.py" in result["contents"]