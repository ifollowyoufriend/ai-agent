from unittest.mock import MagicMock, patch

from agent.tools.llm import ask_model


@patch("agent.tools.llm._get_client")
def test_ask_model(mock_get_client):
    client = MagicMock()
    client.chat.return_value = {
        "message": {
            "content": "READY"
        }
    }
    mock_get_client.return_value = client

    result = ask_model("Hello")

    assert result == "READY"
