from unittest.mock import MagicMock, patch

from agent.tools.llm import ask_model


@patch("agent.tools.llm.client.chat")
def test_ask_model(mock_chat):
    mock_chat.return_value = {
        "message": {
            "content": "READY"
        }
    }

    result = ask_model("Hello")

    assert result == "READY"