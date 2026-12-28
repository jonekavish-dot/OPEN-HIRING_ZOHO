"""Day 1 - Coding Exercise 3: Sum of Digits (5 Marks).

Problem Statement:
    Given an integer, calculate and return the sum of its digits.
    For negative numbers, sum the digits of the absolute value.

Sample Input / Output:
    Input : 1234  -> Output: 10
    Input : 0     -> Output: 0
    Input : -405  -> Output: 9

Instructions:
    Implement sum_of_digits(number) without checking Day-01/answer_key.md.
"""


def sum_of_digits(number: int) -> int | None:
    """Return the sum of the decimal digits of number.

    TODO: Replace `return None` with your baseline implementation.
    """
    _ = number
    return None


def main() -> None:
    """Display the problem summary and run baseline attempt check."""
    print("Exercise 3: Sum of Digits (5 marks)")
    print("Sample tests: 1234 -> 10, 0 -> 0, -405 -> 9")
    result = sum_of_digits(1234)
    if result is None:
        print("Status: Pending baseline attempt (implement sum_of_digits).")
    else:
        for sample in (1234, 0, -405):
            print(f"Input: {sample} -> Output: {sum_of_digits(sample)}")


if __name__ == "__main__":
    main()
