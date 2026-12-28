"""Day 1 - Python Fundamentals Baseline Questions (10 Marks).

Displays the 10 beginner-level Python fundamentals questions without
revealing answers. Record your responses in Day-01/baseline_assessment.md
and evaluate them later using the separate Day-01/answer_key.md.
"""

QUESTIONS = [
    (
        "Q1 [Variables & Data Types]",
        "What is the output of:\n    print(type(3.14))",
    ),
    (
        "Q2 [Variables & Data Types]",
        "Which is a valid Python variable name?\n"
        "    (a) 2value   (b) user-name   (c) total_marks   (d) class",
    ),
    (
        "Q3 [Arithmetic Operators]",
        "What is the output of:\n    print(2 + 3 * 4)",
    ),
    (
        "Q4 [Arithmetic Operators]",
        "What is the output of:\n    print(2 ** 3 + 5)",
    ),
    (
        "Q5 [Floor Division & Modulus]",
        "What is the output of:\n    print(17 // 5)",
    ),
    (
        "Q6 [Floor Division & Modulus]",
        "What is the output of:\n    print(17 % 5)",
    ),
    (
        "Q7 [String Operations]",
        'What is the output of:\n    print("Zoho" * 2 + "!")',
    ),
    (
        "Q8 [String Operations]",
        'What is the output of:\n    word = "Python"\n    print(word[1:4])',
    ),
    (
        "Q9 [Input & Output]",
        "What data type does Python's input() function always return?",
    ),
    (
        "Q10 [Input & Output]",
        "If a user types 20, what happens when this runs?\n"
        '    age = input("Enter age: ")\n    print(age + 1)',
    ),
]


def main() -> None:
    """Print the Day 1 Python fundamentals baseline questionnaire."""
    print("=" * 60)
    print("ZOHO CHALLENGE - DAY 1: PYTHON FUNDAMENTALS (10 MARKS)")
    print("=" * 60)
    print("Instructions: Answer each question (1 mark each).")
    print("Do NOT check Day-01/answer_key.md until finished.\n")

    for prompt_title, question_text in QUESTIONS:
        print(f"{prompt_title}")
        print(f"  {question_text}")
        print("  Your Answer: ____________________\n")

    print("-" * 60)
    print("Total Questions : 10 (10 marks)")
    print("Record answers  : Day-01/baseline_assessment.md")
    print("Answer key      : Day-01/answer_key.md (open after attempting)")
    print("Status          : Pending user attempt")
    print("=" * 60)


if __name__ == "__main__":
    main()
