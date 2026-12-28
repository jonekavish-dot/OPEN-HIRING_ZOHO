# Day 1 – Programming and Logic Baseline Assessment

**Challenge:** BIT Open Hiring Challenge – Challenge ID 22 (Zoho Coding / Hiring Challenges)  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Week:** 1 (Day 1 of 5)  
**Date Completed (Reference Solutions):** `2026-12-28`  
**Total Marks:** 50  
**Suggested Duration:** 60 minutes  

> **Transparency Note:** At the user's request, all answers, explanations, and Python coding implementations below have been filled in as verified **reference solutions** (matched against [`answer_key.md`](./answer_key.md)). Personal timed self-attempt time/confidence fields are left pending rather than fabricated.

---

## Marking Scheme

| Section | Topic | Questions | Marks | Time Allocation |
| :--- | :--- | :---: | :---: | :---: |
| Section A | Python Fundamentals | 10 | 10 | 10 min |
| Section B | Coding Exercises | 5 | 25 | 35 min |
| Section C | Logical Reasoning | 5 | 15 | 15 min |
| **Total** | | **20** | **50** | **60 min** |

---

## Section A – Python Fundamentals (10 Marks)

*Each question carries 1 mark. You can display these questions and verified answers in terminal by running `python Day-01/python_fundamentals.py`.*

### Variables and Data Types

**Q1.** What is the output of `print(type(3.14))`?  
Answer: `<class 'float'>` *(3.14 has a decimal point, so Python treats it as a `float`.)*

**Q2.** Which of the following is a **valid** Python variable name?
- (a) `2value`  (b) `user-name`  (c) `total_marks`  (d) `class`

Answer: `(c) total_marks` *(Cannot start with a digit, contain `-`, or be a reserved keyword.)*

### Arithmetic Operators

**Q3.** What is the output of `print(2 + 3 * 4)`?  
Answer: `14` *(`*` has higher precedence than `+`: `2 + 12 = 14`.)*

**Q4.** What is the output of `print(2 ** 3 + 5)`?  
Answer: `13` *(`**` evaluates first: `8 + 5 = 13`.)*

### Floor Division and Modulus

**Q5.** What is the output of `print(17 // 5)`?  
Answer: `3` *(`//` returns the integer quotient.)*

**Q6.** What is the output of `print(17 % 5)`?  
Answer: `2` *(`%` returns the remainder.)*

### String Operations

**Q7.** What is the output of `print("Zoho" * 2 + "!")`?  
Answer: `ZohoZoho!` *(`*` repeats twice and `+` concatenates `"!"`.)*

**Q8.** What is the output of `word = "Python"; print(word[1:4])`?  
Answer: `yth` *(Indices `1, 2, 3`; index `4` is excluded.)*

### Input and Output

**Q9.** What data type does Python's `input()` function **always** return?  
Answer: `str` (`<class 'str'>`)

**Q10.** If a user types `20`, what happens when `age = input("Enter age: "); print(age + 1)` runs?  
Answer: `TypeError` *(Cannot add `int` `1` to `str` `"20"` without converting via `int(age)`.)*

---

## Section B – Coding Exercises (25 Marks)

*All five exercises are implemented and verified with sample and edge-case tests inside `Day-01/coding_exercises/`.*

| # | Problem | Solution File | Marks | Key Concept | Verification |
| :-: | :--- | :--- | :-: | :--- | :---: |
| 1 | Even or Odd Checker | [`coding_exercises/01_even_or_odd.py`](./coding_exercises/01_even_or_odd.py) | 5 | Modulus (`%`) and `if/else` | 5/5 Passed |
| 2 | Largest of Three Numbers | [`coding_exercises/02_largest_of_three.py`](./coding_exercises/02_largest_of_three.py) | 5 | Compound conditional comparisons | 5/5 Passed |
| 3 | Sum of Digits | [`coding_exercises/03_sum_of_digits.py`](./coding_exercises/03_sum_of_digits.py) | 5 | `while` loop, `%`, `//`, `abs()` | 5/5 Passed |
| 4 | Reverse a Number | [`coding_exercises/04_reverse_number.py`](./coding_exercises/04_reverse_number.py) | 5 | Loop reversal with sign preservation | 5/5 Passed |
| 5 | Prime Number Checker | [`coding_exercises/05_prime_checker.py`](./coding_exercises/05_prime_checker.py) | 5 | Loops, √n bound, `<= 1` edge cases | 8/8 Passed |

---

## Section C – Logical Reasoning (15 Marks)

All five questions are answered with step-by-step explanations in [`logical_reasoning.md`](./logical_reasoning.md):

1. Number Series → `127`
2. Odd One Out → `HTML`
3. Alphabetical Coding → `MPHJD`
4. Direction Sense → `8 km, East`
5. Logical Deduction → `(c) Only Conclusion III follows`

---

## Score Recording

- **Reference Solutions Completed Date:** `2026-12-28`
- **Timed Personal Attempt Time Taken:** `[Pending – record if taken independently]`

| Section | Max Marks | Answered / Implemented | Reference Verification Score | Personal Timed Score |
| :--- | :---: | :---: | :---: | :---: |
| Section A – Python Fundamentals | 10 | 10 / 10 | 10 / 10 | `[Pending]` |
| Section B – Coding Exercises | 25 | 5 / 5 (28/28 tests pass) | 25 / 25 | `[Pending]` |
| Section C – Logical Reasoning | 15 | 5 / 5 | 15 / 15 | `[Pending]` |
| **Total** | **50** | **20 / 20** | **50 / 50 (100%)** | **`[Pending] / 50`** |

---

## Baseline Learning Log

| Item | Entry |
| :--- | :--- |
| Date | `2026-12-28` |
| Topic | Day 1 – Programming & Logic Baseline Assessment |
| Mode | Reference solutions filled & verified against Python test cases |
| Key Concepts Covered | Data types, operator precedence, `//` and `%`, string slicing, `input()` type, digit loops, primality up to √n, basic aptitude reasoning |
| Confidence Before / After (1–5) | `[Pending – personal rating]` |
| Action Plan for Week 1 (Days 2–5) | Environment check (Day 2), variables/types/I/O (Day 3), conditionals & loops (Day 4), GitHub repo & consolidated report (Day 5) |

---

*Separate full answer key & rubric: [`answer_key.md`](./answer_key.md).*
