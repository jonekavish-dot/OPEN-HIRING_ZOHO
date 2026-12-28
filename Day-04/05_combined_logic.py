"""Day 4 - Exercise 5: Prime Number Checker using Loops and Conditions.

Determines whether an integer is a prime number using a while loop and
conditional checks. Handles edge cases: numbers <= 1, 2, even numbers,
composites, and primes.
"""


def is_prime(number: int) -> bool:
    """Return True if number is prime, False otherwise."""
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
    """Read an integer, validate it, and print whether it is prime."""
    raw = input("Enter an integer to check for primality: ").strip()
    try:
        number = int(raw)
    except ValueError:
        print(f"Invalid input: '{raw}' is not a valid integer.")
        return

    if number <= 1:
        print(f"{number} is NOT a prime number (primes must be greater than 1).")
    elif is_prime(number):
        print(f"{number} is a PRIME number.")
    else:
        print(f"{number} is NOT a prime number.")


if __name__ == "__main__":
    main()
