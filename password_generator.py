"""Core logic for the password generator application."""
from __future__ import annotations

import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>/?"


def build_charset_from_toggles(
    include_lowercase: bool,
    include_uppercase: bool,
    include_digits: bool,
    include_symbols: bool,
) -> dict[str, str]:
    charset_groups: dict[str, str] = {}

    if include_lowercase:
        charset_groups["lowercase"] = string.ascii_lowercase
    if include_uppercase:
        charset_groups["uppercase"] = string.ascii_uppercase
    if include_digits:
        charset_groups["digits"] = string.digits
    if include_symbols:
        charset_groups["symbols"] = SYMBOLS

    if not charset_groups:
        raise ValueError("Select at least one character group.")

    return charset_groups


def build_charset(level: int) -> dict[str, str]:
    if level == 1:
        return build_charset_from_toggles(True, False, True, False)
    if level == 2:
        return build_charset_from_toggles(True, True, True, False)
    if level == 3:
        return build_charset_from_toggles(True, True, True, True)
    raise ValueError("Complexity level must be 1, 2, or 3.")


def generate_password(length: int, charset_groups: dict[str, str]) -> str:
    if not 8 <= length <= 64:
        raise ValueError("Password length must be between 8 and 64.")
    if not charset_groups:
        raise ValueError("Character groups cannot be empty.")
    if any(not chars for chars in charset_groups.values()):
        raise ValueError("Character groups cannot contain empty sets.")
    if length < len(charset_groups):
        raise ValueError("Password length is too short for the selected complexity.")

    required = [secrets.choice(chars) for chars in charset_groups.values()]
    all_chars = "".join(charset_groups.values())

    password_chars = required + [
        secrets.choice(all_chars) for _ in range(length - len(required))
    ]
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def validate_password_policy(password: str, charset_groups: dict[str, str]) -> bool:
    if not password or not charset_groups:
        return False

    for chars in charset_groups.values():
        if not any(char in chars for char in password):
            return False
    return True
