from unittest.mock import patch

from agent.planner.planner import Planner


@patch("agent.planner.planner.collect_inventory")
@patch("agent.planner.planner.read_docs")
def test_update_docs_task(mock_read_docs, mock_collect_inventory):
    mock_collect_inventory.return_value = object()
    mock_read_docs.return_value = "# HomeLab"

    planner = Planner()

    result = planner.execute("update_docs")

    assert "inventory" in result
    assert "docs" in result