"""Day 2 - Python Development Environment Verification Program.

Verifies that Python executes properly from the terminal / VS Code,
displays runtime details, and runs a quick basic logic check.
"""

import platform
import sys


def main() -> None:
    """Print Python runtime details and run a basic sanity check."""
    print("=" * 55)
    print("ZOHO CHALLENGE - DAY 2: ENVIRONMENT VERIFICATION")
    print("=" * 55)
    print(f"Python Version : {platform.python_version()}")
    print(f"Executable     : {sys.executable}")
    print(f"Operating Sys  : {platform.system()} {platform.release()}")
    print("-" * 55)

    # Simple arithmetic and loop sanity check
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    print(f"Sample List    : {numbers}")
    print(f"Sum of List    : {total}")
    print("Status         : Python environment is working correctly!")
    print("=" * 55)


if __name__ == "__main__":
    main()
