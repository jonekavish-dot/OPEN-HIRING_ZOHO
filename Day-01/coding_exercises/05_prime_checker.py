"""Day 1 - Coding Exercise 5: Prime Number Checker (5 Marks).

Problem Statement:
    Given an integer, determine whether it is a prime number.
    A prime number is an integer greater than 1 with exactly two positive
    divisors: 1 and itself.

Sample Input / Output:
    Input : 2   -> Output: True
    Input : 17  -> Output: True
    Input : 18  -> Output: False
    Input : 1   -> Output: False
    Input : 0   -> Output: False
    Input : -5  -> Output: False
"""


def is_prime(number: int) -> bool:
    """Return True if number is prime, otherwise False."""
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def main() -> None:
    """Run sample and edge-case checks for is_prime."""
    print("Exercise 5: Prime Number Checker (5 marks)")
    test_cases = [
        (-5, False),
        (0, False),
        (1, False),
        (2, True),
        (17, True),
        (18, False),
        (29, True),
        (49, False),
    ]
    all_passed = True
    for value, expected in test_cases:
        actual = is_prime(value)
        status = "PASS" if actual == expected else "FAIL"
        all_passed = all_passed and (actual == expected)
        print(f"Input: {value:>3} -> Output: {str(actual):<5} (Expected: {str(expected):<5}) [{status}]")
    print(f"Result: {'All tests passed' if all_passed else 'Some tests failed'}")


if __name__ == "__main__":
    main()
