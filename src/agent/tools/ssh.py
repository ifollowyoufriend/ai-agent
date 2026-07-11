import os
import socket
from dotenv import load_dotenv
import paramiko

load_dotenv()


def run_command(command: str) -> str:
    """Run a command over SSH and return its output."""

    host = os.environ["SSH_HOST"]
    port = int(os.environ.get("SSH_PORT", "22"))
    username = os.environ["SSH_USER"]
    password = os.environ["SSH_PASSWORD"]

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(
            hostname=host,
            port=port,
            username=username,
            password=password,
            timeout=10,
        )

        stdin, stdout, stderr = client.exec_command(command)

        error = stderr.read().decode().strip()
        output = stdout.read().decode().strip()

        if error:
            raise RuntimeError(error)

        return output

    finally:
        client.close()


def test_connection() -> str:
    """Connect to the SSH server and return its hostname."""

    return run_command("hostname")


def get_hostname() -> str:
    """Return the current hostname using Python's socket module."""
    return socket.gethostname()
