import subprocess


def run_tests() -> bool:
    """Run the project's test suite."""

    result = subprocess.run(
        ["make", "check"],
        capture_output=True,
        text=True,
    )

    return result.returncode == 0