"""Day 1 - Coding Exercise 2: Largest of Three Numbers (5 Marks).

Problem Statement:
    Given three numbers, find and return the largest among them.
    Handle ties and negative numbers properly.

Sample Input / Output:
    Input : 10, 25, 15  -> Output: 25
    Input : -5, -2, -9  -> Output: -2
    Input : 7, 7, 3     -> Output: 7

Instructions:
    Implement largest_of_three(a, b, c) without checking Day-01/answer_key.md.
"""


def largest_of_three(a: float, b: float, c: float) -> float | None:
    """Return the largest of three numbers.

    TODO: Replace `return None` with your baseline implementation.
    """
    _ = (a, b, c)
    return None


def main() -> None:
    """Display the problem summary and run baseline attempt check."""
    print("Exercise 2: Largest of Three Numbers (5 marks)")
    print("Sample tests: (10,25,15)->25, (-5,-2,-9)->-2, (7,7,3)->7")
    result = largest_of_three(10, 25, 15)
    if result is None:
        print("Status: Pending baseline attempt (implement largest_of_three).")
    else:
        for sample in ((10, 25, 15), (-5, -2, -9), (7, 7, 3)):
            print(f"Input: {sample} -> Output: {largest_of_three(*sample)}")


if __name__ == "__main__":
    main()
