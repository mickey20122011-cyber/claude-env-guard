import json
import subprocess
import sys
import unittest
from pathlib import Path

HOOK = Path(__file__).with_name("env_guard.py")


def run(text):
    return subprocess.run([sys.executable, HOOK], input=text, text=True, capture_output=True).returncode


class EnvGuardTest(unittest.TestCase):
    def check(self, code, cases):
        for field, value in cases:
            with self.subTest(value=value):
                self.assertEqual(run(json.dumps({"tool_input": {field: value}})), code)

    def test_blocks(self):
        self.check(2, [
            ("file_path", "/app/.env"),
            ("file_path", "/app/.env.local"),
            ("file_path", "/app/.env.example.local"),
            ("glob", "**/.env*"),
            ("command", "cat .env"),
            ("command", "cat .env.example .env"),
            ("command", "grep KEY <.env"),
        ])

    def test_allows(self):
        self.check(0, [
            ("file_path", "/app/.env.example"),
            ("file_path", "/app/.environment"),
            ("file_path", "/app/config.env.ts"),
            ("command", "node -e 'process.env.HOME'"),
            ("command", "ls"),
        ])

    def test_bad_input_blocks(self):
        self.assertEqual(run("not json"), 2)


if __name__ == "__main__":
    unittest.main()
