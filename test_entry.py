# SPDX-License-Identifier: MIT
"""Format and gate tests for the outage alert entry."""

import re
import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_gate_length(self) -> None:
        # Sealed gate: UTF-8 text of 1 to 140 characters, not only whitespace.
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 140)
        self.assertTrue(ENTRY.strip())
        ENTRY.encode("utf-8")

    def test_single_line(self) -> None:
        self.assertNotIn("\n", ENTRY)

    def test_exactly_three_words_before_parenthesis(self) -> None:
        match = re.fullmatch(r"(\S+) (\S+) (\S+) \((.+)\)", ENTRY)
        self.assertIsNotNone(match, ENTRY)
        assert match is not None
        self.assertEqual(len(match.groups()[:3]), 3)
        # Brief parenthetical reason, non-empty.
        self.assertTrue(match.group(4).strip())
        self.assertLessEqual(len(match.group(4).split()), 8)


if __name__ == "__main__":
    unittest.main()
