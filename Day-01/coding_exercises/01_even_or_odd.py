"""Day 1 - Coding Exercise 1: Even or Odd Checker (5 Marks).

Problem Statement:
    Read an integer from the user and determine whether it is Even or Odd.

Sample Input / Output:
    Input : 7   -> Output: Odd
    Input : 12  -> Output: Even
    Input : 0   -> Output: Even
    Input : -4  -> Output: Even

Instructions:
    Implement check_even_or_odd(number) without checking Day-01/answer_key.md.
"""


def check_even_or_odd(number: int) -> str | None:
    """Return 'Even' if number is even, 'Odd' if odd.

    TODO: Replace `return None` with your baseline implementation.
    """
    _ = number
    return None


def main() -> None:
    """Display the problem summary and run baseline attempt check."""
    print("Exercise 1: Even or Odd Checker (5 marks)")
    print("Sample tests: 7 -> Odd, 12 -> Even, 0 -> Even, -4 -> Even")
    result = check_even_or_odd(7)
    if result is None:
        print("Status: Pending baseline attempt (implement check_even_or_odd).")
    else:
        for sample in (7, 12, 0, -4):
            print(f"Input: {sample} -> Output: {check_even_or_odd(sample)}")


if __name__ == "__main__":
    main()
