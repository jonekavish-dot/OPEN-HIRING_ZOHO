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

Instructions:
    Implement is_prime(number) without checking Day-01/answer_key.md.
"""


def is_prime(number: int) -> bool | None:
    """Return True if number is prime, otherwise False.

    TODO: Replace `return None` with your baseline implementation.
    """
    _ = number
    return None


def main() -> None:
    """Display the problem summary and run baseline attempt check."""
    print("Exercise 5: Prime Number Checker (5 marks)")
    print("Sample tests: 2->True, 17->True, 18->False, 1->False, 0->False, -5->False")
    result = is_prime(17)
    if result is None:
        print("Status: Pending baseline attempt (implement is_prime).")
    else:
        for sample in (2, 17, 18, 1, 0, -5):
            print(f"Input: {sample} -> Output: {is_prime(sample)}")


if __name__ == "__main__":
    main()
