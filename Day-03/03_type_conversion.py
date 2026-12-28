"""Day 3 - Program 3: Type Conversion using int(), float(), and str().

Demonstrates:
    1. Converting string inputs to int and float
    2. Converting numeric results back to str for string concatenation
    3. Verifying types before and after conversion using type()
    4. Safe handling of invalid conversions with try/except ValueError
"""


def demonstrate_static_conversions() -> None:
    """Show explicit int(), float(), and str() conversions with type checks."""
    print("--- Built-in Type Conversion Examples ---")

    num_str = "42"
    num_int = int(num_str)
    print(f"'{num_str}' ({type(num_str).__name__}) -> int() -> {num_int} ({type(num_int).__name__})")

    price_str = "199.75"
    price_float = float(price_str)
    print(
        f"'{price_str}' ({type(price_str).__name__}) -> float() -> "
        f"{price_float} ({type(price_float).__name__})"
    )

    truncated_int = int(price_float)
    print(
        f"{price_float} ({type(price_float).__name__}) -> int() -> "
        f"{truncated_int} ({type(truncated_int).__name__}) [decimal truncated]"
    )

    score = 95
    score_str = str(score)
    message = "Score recorded: " + score_str + "/100"
    print(
        f"{score} ({type(score).__name__}) -> str() -> '{score_str}' "
        f"({type(score_str).__name__}) | Message: {message}"
    )


def interactive_conversion() -> None:
    """Read raw user inputs, convert safely, and report the sum."""
    print("\n--- Interactive Safe Conversion ---")
    raw_int = input("Enter a whole number (int): ").strip()
    raw_float = input("Enter a decimal number (float): ").strip()

    print(f"Raw types from input() -> first: {type(raw_int).__name__}, second: {type(raw_float).__name__}")

    try:
        first_num = int(raw_int)
        second_num = float(raw_float)
    except ValueError as error:
        print(f"Conversion Error: could not convert input to number ({error}).")
        return

    total = first_num + second_num
    total_text = str(total)
    print(f"Converted values       -> {first_num} ({type(first_num).__name__}), {second_num} ({type(second_num).__name__})")
    print(f"Sum (numeric)          -> {total} ({type(total).__name__})")
    print(f"Sum (as string)        -> '{total_text}' ({type(total_text).__name__})")
    print(f"Concatenated message   -> " + "Total is " + total_text)


def main() -> None:
    """Run static and interactive type conversion demonstrations."""
    print("=" * 60)
    print("DAY 3 - TYPE CONVERSION DEMONSTRATION")
    print("=" * 60)
    demonstrate_static_conversions()
    interactive_conversion()
    print("=" * 60)


if __name__ == "__main__":
    main()
