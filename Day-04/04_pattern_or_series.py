"""Day 4 - Exercise 4: Multiplication Table using Loops.

Generates the multiplication table for a given integer up to a specified
limit (default: 10) using a for loop, with input validation.
"""


def print_multiplication_table(number: int, limit: int = 10) -> None:
    """Display the multiplication table of number from 1 to limit."""
    print(f"\nMultiplication Table for {number} (1 to {limit}):")
    print("-" * 30)
    for multiplier in range(1, limit + 1):
        print(f"{number} x {multiplier:2d} = {number * multiplier}")


def main() -> None:
    """Read the base number and table limit, validate, and print the table."""
    raw_number = input("Enter an integer for the table: ").strip()
    raw_limit = input("Enter table limit (press Enter for 10): ").strip()

    try:
        number = int(raw_number)
    except ValueError:
        print(f"Invalid input: '{raw_number}' is not a valid integer.")
        return

    if not raw_limit:
        limit = 10
    else:
        try:
            limit = int(raw_limit)
        except ValueError:
            print(f"Invalid input: '{raw_limit}' is not a valid integer limit.")
            return

    if limit <= 0:
        print("Invalid input: table limit must be a positive integer.")
        return

    print_multiplication_table(number, limit)


if __name__ == "__main__":
    main()
