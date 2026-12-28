"""Day 4 - Exercise 2: Largest of Three Numbers using Conditional Statements.

Finds the largest value among three numbers entered by the user.
Handles decimals, negative values, and equal (tied) values.
"""


def find_largest(first: float, second: float, third: float) -> float:
    """Return the largest of three numbers using if/elif/else conditions."""
    if first >= second and first >= third:
        return first
    elif second >= first and second >= third:
        return second
    else:
        return third


def format_number(value: float) -> str:
    """Display whole-valued floats cleanly without trailing '.0'."""
    if value.is_integer():
        return str(int(value))
    return str(value)


def main() -> None:
    """Read three numbers, validate them, and display the largest."""
    raw_first = input("Enter first number: ").strip()
    raw_second = input("Enter second number: ").strip()
    raw_third = input("Enter third number: ").strip()

    try:
        num1 = float(raw_first)
        num2 = float(raw_second)
        num3 = float(raw_third)
    except ValueError:
        print("Invalid input: please enter valid numeric values.")
        return

    largest = find_largest(num1, num2, num3)
    if num1 == num2 == num3:
        print(f"All three numbers are equal: {format_number(largest)}.")
    else:
        print(f"The largest number is: {format_number(largest)}.")


if __name__ == "__main__":
    main()
