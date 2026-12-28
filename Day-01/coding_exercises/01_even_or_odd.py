"""Day 1 - Coding Exercise 1: Even or Odd Checker (5 Marks).

Problem Statement:
    Read an integer from the user and determine whether it is Even or Odd.

Sample Input / Output:
    Input : 7   -> Output: Odd
    Input : 12  -> Output: Even
    Input : 0   -> Output: Even
    Input : -4  -> Output: Even
"""


def check_even_or_odd(number: int) -> str:
    """Return 'Even' if number is divisible by 2, otherwise 'Odd'."""
    if number % 2 == 0:
        return "Even"
    return "Odd"


def main() -> None:
    """Run sample and edge-case checks for check_even_or_odd."""
    print("Exercise 1: Even or Odd Checker (5 marks)")
    test_cases = [
        (7, "Odd"),
        (12, "Even"),
        (0, "Even"),
        (-4, "Even"),
        (-9, "Odd"),
    ]
    all_passed = True
    for value, expected in test_cases:
        actual = check_even_or_odd(value)
        status = "PASS" if actual == expected else "FAIL"
        all_passed = all_passed and (actual == expected)
        print(f"Input: {value:>3} -> Output: {actual:<4} (Expected: {expected}) [{status}]")
    print(f"Result: {'All tests passed' if all_passed else 'Some tests failed'}")


if __name__ == "__main__":
    main()
