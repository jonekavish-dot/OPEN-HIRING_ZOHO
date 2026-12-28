"""Day 1 - Python Fundamentals Baseline Assessment (10 Marks).

Displays all 10 beginner-level Python fundamentals questions alongside
their verified answers and brief explanations (reference key in
Day-01/answer_key.md).
"""

QUESTIONS_AND_ANSWERS = [
    (
        "Q1 [Variables & Data Types]",
        "print(type(3.14))",
        "<class 'float'>",
        "3.14 contains a decimal point, so Python treats it as float.",
    ),
    (
        "Q2 [Variables & Data Types]",
        "Valid variable name: (a) 2value (b) user-name (c) total_marks (d) class",
        "(c) total_marks",
        "Identifiers cannot start with a digit, contain '-', or be keywords.",
    ),
    (
        "Q3 [Arithmetic Operators]",
        "print(2 + 3 * 4)",
        "14",
        "Multiplication has higher precedence than addition: 2 + 12 = 14.",
    ),
    (
        "Q4 [Arithmetic Operators]",
        "print(2 ** 3 + 5)",
        "13",
        "Exponentiation runs first: 2 ** 3 = 8, then 8 + 5 = 13.",
    ),
    (
        "Q5 [Floor Division & Modulus]",
        "print(17 // 5)",
        "3",
        "// returns the integer quotient (17 = 5 * 3 + 2).",
    ),
    (
        "Q6 [Floor Division & Modulus]",
        "print(17 % 5)",
        "2",
        "% returns the remainder (17 = 5 * 3 + 2).",
    ),
    (
        "Q7 [String Operations]",
        'print("Zoho" * 2 + "!")',
        "ZohoZoho!",
        "* repeats the string twice and + concatenates '!'.",
    ),
    (
        "Q8 [String Operations]",
        'word = "Python"; print(word[1:4])',
        "yth",
        "Slice [1:4] includes indices 1, 2, 3 and excludes index 4.",
    ),
    (
        "Q9 [Input & Output]",
        "Data type always returned by input()?",
        "str (<class 'str'>)",
        "input() always returns user input as a string.",
    ),
    (
        "Q10 [Input & Output]",
        'age = input("Enter age: "); print(age + 1)  # user enters 20',
        "TypeError",
        "Cannot add int (1) to str ('20') without converting via int(age).",
    ),
]


def main() -> None:
    """Print the 10 Python fundamentals questions with verified answers."""
    print("=" * 65)
    print("ZOHO CHALLENGE - DAY 1: PYTHON FUNDAMENTALS (10 MARKS)")
    print("=" * 65)
    for title, prompt, answer, note in QUESTIONS_AND_ANSWERS:
        print(f"{title}")
        print(f"  Question : {prompt}")
        print(f"  Answer   : {answer}")
        print(f"  Reason   : {note}\n")
    print("-" * 65)
    print("Reference Answers Verified : 10 / 10 (10 marks)")
    print("Note: Separate key also maintained in Day-01/answer_key.md")
    print("=" * 65)


if __name__ == "__main__":
    main()
