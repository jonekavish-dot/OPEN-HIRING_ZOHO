"""Day 1 - Coding Exercise 2: Largest of Three Numbers (5 Marks).

Problem Statement:
    Given three numbers, find and return the largest among them.
    Handle ties and negative numbers properly.

Sample Input / Output:
    Input : 10, 25, 15  -> Output: 25
    Input : -5, -2, -9  -> Output: -2
    Input : 7, 7, 3     -> Output: 7
"""


def largest_of_three(a: float, b: float, c: float) -> float:
    """Return the largest of three numbers using conditional comparisons."""
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


def main() -> None:
    """Run sample and edge-case checks for largest_of_three."""
    print("Exercise 2: Largest of Three Numbers (5 marks)")
    test_cases = [
        ((10, 25, 15), 25),
        ((-5, -2, -9), -2),
        ((7, 7, 3), 7),
        ((4, 4, 4), 4),
        ((3.5, 3.2, 3.9), 3.9),
    ]
    all_passed = True
    for values, expected in test_cases:
        actual = largest_of_three(*values)
        status = "PASS" if actual == expected else "FAIL"
        all_passed = all_passed and (actual == expected)
        print(f"Input: {str(values):<16} -> Output: {actual} (Expected: {expected}) [{status}]")
    print(f"Result: {'All tests passed' if all_passed else 'Some tests failed'}")


if __name__ == "__main__":
    main()
