import subprocess


def run_tests() -> tuple[bool, str]:
    """Run the project's test suite."""

    result = subprocess.run(
        ["make", "check"],
        capture_output=True,
        text=True,
    )

    output = result.stdout

    if result.stderr:
        output += "\n" + result.stderr

    return result.returncode == 0, output