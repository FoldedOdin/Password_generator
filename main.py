"""CLI entry point for the password generator application."""
from __future__ import annotations

from password_generator import build_charset, generate_password


def prompt_length() -> int:
    while True:
        raw = input("Enter password length (8-64): ").strip()
        try:
            length = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if 8 <= length <= 64:
            return length
        print("Length must be between 8 and 64.")


def prompt_level() -> int:
    print("\nComplexity levels:")
    print("1. Easy   (lowercase + digits)")
    print("2. Medium (lowercase + uppercase + digits)")
    print("3. Strong (lowercase + uppercase + digits + symbols)")

    while True:
        raw = input("Choose complexity (1/2/3): ").strip()
        if raw in {"1", "2", "3"}:
            return int(raw)
        print("Invalid choice. Enter 1, 2, or 3.")


def main() -> None:
    print("Password Generator")

    while True:
        length = prompt_length()
        level = prompt_level()

        charset_groups = build_charset(level)
        password = generate_password(length, charset_groups)
        print(f"Generated password: {password}")

        again = input("Generate another password? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Goodbye.")
            break


if __name__ == "__main__":
    main()
