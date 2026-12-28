"""Day 1 - Coding Exercise 3: Sum of Digits (5 Marks).

Problem Statement:
    Given an integer, calculate and return the sum of its digits.
    For negative numbers, sum the digits of the absolute value.

Sample Input / Output:
    Input : 1234  -> Output: 10
    Input : 0     -> Output: 0
    Input : -405  -> Output: 9
"""


def sum_of_digits(number: int) -> int:
    """Return the sum of the decimal digits of number."""
    remaining = abs(number)
    total = 0
    while remaining > 0:
        total += remaining % 10
        remaining //= 10
    return total


def main() -> None:
    """Run sample and edge-case checks for sum_of_digits."""
    print("Exercise 3: Sum of Digits (5 marks)")
    test_cases = [
        (1234, 10),
        (0, 0),
        (-405, 9),
        (7, 7),
        (99999, 45),
    ]
    all_passed = True
    for value, expected in test_cases:
        actual = sum_of_digits(value)
        status = "PASS" if actual == expected else "FAIL"
        all_passed = all_passed and (actual == expected)
        print(f"Input: {value:>6} -> Output: {actual:>2} (Expected: {expected:>2}) [{status}]")
    print(f"Result: {'All tests passed' if all_passed else 'Some tests failed'}")


if __name__ == "__main__":
    main()
