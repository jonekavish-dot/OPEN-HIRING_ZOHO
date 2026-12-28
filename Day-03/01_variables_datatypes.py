"""Day 3 - Program 1: Variables, Data Types, and type() Checking.

Demonstrates:
    1. Variable declaration and assignment
    2. Integer (int), Float (float), String (str), and Boolean (bool)
    3. Type checking using type()
    4. Formatted output using f-strings
"""


def main() -> None:
    """Declare core Python data types and display their values and types."""
    # Variable declaration and assignment
    candidate_name = "Kavish"          # str: text data
    challenge_id = 22                  # int: whole number
    mock_score_percentage = 84.5       # float: decimal number
    is_week1_active = True             # bool: logical True/False

    print("=" * 60)
    print("DAY 3 - VARIABLES AND CORE DATA TYPES")
    print("=" * 60)

    print(f"Candidate Name : {candidate_name} | Type: {type(candidate_name)}")
    print(f"Challenge ID   : {challenge_id} | Type: {type(challenge_id)}")
    print(f"Mock Score (%) : {mock_score_percentage} | Type: {type(mock_score_percentage)}")
    print(f"Week 1 Active  : {is_week1_active} | Type: {type(is_week1_active)}")

    # Dynamic typing demonstration: reassigning a variable to another value
    progress_value = 25
    print("\n--- Dynamic Typing Demonstration ---")
    print(f"Before reassignment : {progress_value} ({type(progress_value).__name__})")
    progress_value = "25% complete"
    print(f"After reassignment  : {progress_value} ({type(progress_value).__name__})")

    # Basic arithmetic using int and float
    total_exercises = 5
    completed_exercises = 4
    completion_ratio = (completed_exercises / total_exercises) * 100
    print("\n--- Expression Result Type ---")
    print(
        f"Completed {completed_exercises}/{total_exercises} -> "
        f"{completion_ratio:.1f}% ({type(completion_ratio).__name__})"
    )
    print("=" * 60)


if __name__ == "__main__":
    main()
