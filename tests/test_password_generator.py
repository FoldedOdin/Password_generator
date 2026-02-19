from __future__ import annotations

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from password_generator import (
    build_charset,
    build_charset_from_toggles,
    generate_password,
    validate_password_policy,
)


class PasswordGeneratorTests(unittest.TestCase):
    def test_generate_password_matches_requested_length(self) -> None:
        charset = build_charset(3)
        password = generate_password(20, charset)
        self.assertEqual(len(password), 20)

    def test_password_policy_satisfied_for_all_levels(self) -> None:
        for level in (1, 2, 3):
            charset = build_charset(level)
            password = generate_password(16, charset)
            self.assertTrue(validate_password_policy(password, charset))

    def test_multiple_generations_are_not_identical(self) -> None:
        charset = build_charset(3)
        generated = {generate_password(16, charset) for _ in range(20)}
        self.assertGreater(len(generated), 1)

    def test_invalid_length_rejected(self) -> None:
        charset = build_charset(1)
        with self.assertRaises(ValueError):
            generate_password(4, charset)
        with self.assertRaises(ValueError):
            generate_password(100, charset)

    def test_invalid_level_rejected(self) -> None:
        with self.assertRaises(ValueError):
            build_charset(0)

    def test_length_too_short_for_selected_complexity(self) -> None:
        charset = build_charset(3)
        with self.assertRaises(ValueError):
            generate_password(3, charset)

    def test_build_charset_from_toggles_requires_one_group(self) -> None:
        with self.assertRaises(ValueError):
            build_charset_from_toggles(False, False, False, False)

    def test_build_charset_from_toggles_uses_selected_groups(self) -> None:
        charset = build_charset_from_toggles(True, False, True, False)
        self.assertEqual(set(charset.keys()), {"lowercase", "digits"})


if __name__ == "__main__":
    unittest.main()
