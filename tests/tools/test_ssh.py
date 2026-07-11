import socket
import unittest

from agent.tools.ssh import get_hostname


class TestSSH(unittest.TestCase):
    def test_get_hostname(self):
        self.assertEqual(get_hostname(), socket.gethostname())


if __name__ == "__main__":
    unittest.main()
