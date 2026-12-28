"""Day 4 - Exercise 1: Even or Odd Checker using Conditional Statements.

Checks whether a user-entered integer is even or odd.
Handles positive numbers, negative numbers, zero, and invalid inputs.
"""


def classify_even_odd(number: int) -> str:
    """Return 'Even' if number is divisible by 2, otherwise 'Odd'."""
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


def main() -> None:
    """Read an integer, validate input, and print whether it is even or odd."""
    raw = input("Enter an integer: ").strip()
    try:
        number = int(raw)
    except ValueError:
        print(f"Invalid input: '{raw}' is not a valid integer.")
        return

    result = classify_even_odd(number)
    print(f"{number} is {result}.")


if __name__ == "__main__":
    main()
