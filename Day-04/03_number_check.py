"""Day 4 - Exercise 3: Number Classification (Positive, Negative, or Zero).

Classifies a numeric input as Positive, Negative, or Zero using
if / elif / else conditional statements.
"""


def classify_number(number: float) -> str:
    """Return 'Positive', 'Negative', or 'Zero' for a given number."""
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


def main() -> None:
    """Read a number, validate input, and print its classification."""
    raw = input("Enter a number: ").strip()
    try:
        number = float(raw)
    except ValueError:
        print(f"Invalid input: '{raw}' is not a valid number.")
        return

    display = int(number) if number.is_integer() else number
    print(f"{display} is {classify_number(number)}.")


if __name__ == "__main__":
    main()
