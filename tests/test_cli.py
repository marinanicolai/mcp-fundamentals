import io
import unittest
from contextlib import redirect_stdout

from mcp_fundamentals import main


class MainTests(unittest.TestCase):
    def test_main_prints_greeting(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue(), "Hello from mcp-fundamentals!\n")


if __name__ == "__main__":
    unittest.main()
