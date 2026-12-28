"""Day 1 - Coding Exercise 4: Reverse a Number (5 Marks).

Problem Statement:
    Given an integer, reverse its digits and return the resulting integer.
    Preserve the negative sign for negative numbers.

Sample Input / Output:
    Input : 1234  -> Output: 4321
    Input : 1200  -> Output: 21
    Input : 0     -> Output: 0
    Input : -45   -> Output: -54
"""


def reverse_number(number: int) -> int:
    """Return the integer obtained by reversing the digits of number."""
    sign = -1 if number < 0 else 1
    remaining = abs(number)
    reversed_value = 0
    while remaining > 0:
        reversed_value = reversed_value * 10 + (remaining % 10)
        remaining //= 10
    return sign * reversed_value


def main() -> None:
    """Run sample and edge-case checks for reverse_number."""
    print("Exercise 4: Reverse a Number (5 marks)")
    test_cases = [
        (1234, 4321),
        (1200, 21),
        (0, 0),
        (-45, -54),
        (7, 7),
    ]
    all_passed = True
    for value, expected in test_cases:
        actual = reverse_number(value)
        status = "PASS" if actual == expected else "FAIL"
        all_passed = all_passed and (actual == expected)
        print(f"Input: {value:>5} -> Output: {actual:>5} (Expected: {expected:>5}) [{status}]")
    print(f"Result: {'All tests passed' if all_passed else 'Some tests failed'}")


if __name__ == "__main__":
    main()
