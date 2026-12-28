"""Day 3 - Program 2: User Input, Formatted Output, and Basic Validation.

Demonstrates:
    1. Reading user input using input()
    2. Basic validation for strings, integers, and floats
    3. Clean formatted output using f-strings
"""


def get_non_empty_text(prompt: str) -> str:
    """Read and validate a non-empty text string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Invalid input: value cannot be empty. Please try again.")


def get_positive_int(prompt: str) -> int:
    """Read and validate a positive integer."""
    while True:
        raw = input(prompt).strip()
        try:
            number = int(raw)
            if number > 0:
                return number
            print("Invalid input: please enter a positive whole number.")
        except ValueError:
            print(f"Invalid input: '{raw}' is not a valid whole number.")


def get_percentage(prompt: str) -> float:
    """Read and validate a percentage between 0 and 100 inclusive."""
    while True:
        raw = input(prompt).strip()
        try:
            score = float(raw)
            if 0.0 <= score <= 100.0:
                return score
            print("Invalid input: percentage must be between 0 and 100.")
        except ValueError:
            print(f"Invalid input: '{raw}' is not a valid decimal number.")


def main() -> None:
    """Collect candidate practice details and print a formatted summary."""
    print("=" * 55)
    print("DAY 3 - INPUT, OUTPUT & BASIC VALIDATION")
    print("=" * 55)

    name = get_non_empty_text("Enter your name: ")
    problems_solved = get_positive_int("Enter problems solved today: ")
    target_accuracy = get_percentage("Enter target accuracy (0-100): ")
    language = get_non_empty_text("Enter primary language: ")

    print("\n--- Formatted Practice Summary ---")
    print(f"Student Name     : {name}")
    print(f"Primary Language : {language}")
    print(f"Problems Solved  : {problems_solved}")
    print(f"Target Accuracy  : {target_accuracy:.2f}%")
    print(f"Input Status     : All fields validated successfully.")
    print("=" * 55)


if __name__ == "__main__":
    main()
