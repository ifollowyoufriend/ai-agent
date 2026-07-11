import unittest
from unittest.mock import patch

from agent.tools import ssh

class TestSSH(unittest.TestCase):
    @patch("agent.tools.ssh.socket.gethostname")
    def test_get_hostname(self, mock_gethostname):
        """Test that get_hostname returns the expected hostname."""
        mock_gethostname.return_value = "test-hostname"
        self.assertEqual(ssh.get_hostname(), "test-hostname")
