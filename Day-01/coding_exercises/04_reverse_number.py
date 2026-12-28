"""Day 1 - Coding Exercise 4: Reverse a Number (5 Marks).

Problem Statement:
    Given an integer, reverse its digits and return the resulting integer.
    Preserve the negative sign for negative numbers.

Sample Input / Output:
    Input : 1234  -> Output: 4321
    Input : 1200  -> Output: 21
    Input : 0     -> Output: 0
    Input : -45   -> Output: -54

Instructions:
    Implement reverse_number(number) without checking Day-01/answer_key.md.
"""


def reverse_number(number: int) -> int | None:
    """Return the integer obtained by reversing the digits of number.

    TODO: Replace `return None` with your baseline implementation.
    """
    _ = number
    return None


def main() -> None:
    """Display the problem summary and run baseline attempt check."""
    print("Exercise 4: Reverse a Number (5 marks)")
    print("Sample tests: 1234 -> 4321, 1200 -> 21, 0 -> 0, -45 -> -54")
    result = reverse_number(1234)
    if result is None:
        print("Status: Pending baseline attempt (implement reverse_number).")
    else:
        for sample in (1234, 1200, 0, -45):
            print(f"Input: {sample} -> Output: {reverse_number(sample)}")


if __name__ == "__main__":
    main()
