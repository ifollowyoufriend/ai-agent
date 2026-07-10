from unittest.mock import MagicMock, patch

from agent.tools.test_runner import run_tests


@patch("agent.tools.test_runner.subprocess.run")
def test_run_tests_success(mock_run):
    mock_run.return_value = MagicMock(returncode=0)

    assert run_tests() is True


@patch("agent.tools.test_runner.subprocess.run")
def test_run_tests_failure(mock_run):
    mock_run.return_value = MagicMock(returncode=1)

    assert run_tests() is False