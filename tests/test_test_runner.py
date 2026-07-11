from unittest.mock import MagicMock, patch

from agent.tools.test_runner import run_tests


@patch("agent.tools.test_runner.subprocess.run")
def test_run_tests_success(mock_run):
    mock_run.return_value = MagicMock(
        returncode=0,
        stdout="All tests passed.",
        stderr="",
    )

    passed, output = run_tests()

    assert passed is True
    assert output == "All tests passed."


@patch("agent.tools.test_runner.subprocess.run")
def test_run_tests_failure(mock_run):
    mock_run.return_value = MagicMock(
        returncode=1,
        stdout="",
        stderr="Some tests failed.",
    )

    passed, output = run_tests()

    assert passed is False
    assert "Some tests failed." in output