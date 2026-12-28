# Day 4 – Conditional and Loop Exercises Baseline Report

**Challenge:** BIT Open Hiring Challenge – Challenge ID 22 (Zoho Coding / Hiring Challenges)  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Week:** 1 (Day 4 of 5)  
**Verification Date:** `2026-12-28`  
**Python Version:** `Python 3.14.3`  

---

## 1. Objective

Solve five foundational Python programming exercises using `if`, `elif`, `else`, `for`, and `while` statements, with clean input validation and edge-case handling suitable for coding hiring challenges.

---

## 2. Exercise Overview

| # | Exercise | File | Control Structures Used |
| :-: | :--- | :--- | :--- |
| 1 | Even or Odd Checker | `01_even_odd.py` | `if` / `else`, `try/except ValueError` |
| 2 | Largest of Three Numbers | `02_largest_of_three.py` | `if` / `elif` / `else`, compound comparisons |
| 3 | Number Classification (Positive / Negative / Zero) | `03_number_check.py` | `if` / `elif` / `else` |
| 4 | Multiplication Table | `04_pattern_or_series.py` | `for` loop (`range()`), optional default limit |
| 5 | Prime Number Checker | `05_combined_logic.py` | `if` / `elif` / `else` + `while` loop (`divisor * divisor <= n`) |

---

## 3. Verified Test Cases & Actual Execution Results

### 3.1 `Day-04/01_even_odd.py` – Even or Odd

| Input | Expected Output | Actual Output | Status |
| :---: | :--- | :--- | :---: |
| `10` | `10 is Even.` | `10 is Even.` | Pass |
| `7` | `7 is Odd.` | `7 is Odd.` | Pass |
| `0` | `0 is Even.` | `0 is Even.` | Pass |
| `-4` | `-4 is Even.` | `-4 is Even.` | Pass |
| `-9` | `-9 is Odd.` | `-9 is Odd.` | Pass |
| `abc` | Invalid integer error | `Invalid input: 'abc' is not a valid integer.` | Pass |

### 3.2 `Day-04/02_largest_of_three.py` – Largest of Three Numbers

| Input | Expected Output | Actual Output | Status |
| :---: | :--- | :--- | :---: |
| `10, 25, 15` | `The largest number is: 25.` | `The largest number is: 25.` | Pass |
| `-5, -2, -9` | `The largest number is: -2.` | `The largest number is: -2.` | Pass |
| `7, 7, 3` | `The largest number is: 7.` | `The largest number is: 7.` | Pass |
| `4, 4, 4` | `All three numbers are equal: 4.` | `All three numbers are equal: 4.` | Pass |
| `3.5, 3.2, 3.9` | `The largest number is: 3.9.` | `The largest number is: 3.9.` | Pass |
| `x, 2, 3` | Invalid numeric error | `Invalid input: please enter valid numeric values.` | Pass |

### 3.3 `Day-04/03_number_check.py` – Number Classification

| Input | Expected Output | Actual Output | Status |
| :---: | :--- | :--- | :---: |
| `12` | `12 is Positive.` | `12 is Positive.` | Pass |
| `-8` | `-8 is Negative.` | `-8 is Negative.` | Pass |
| `0` | `0 is Zero.` | `0 is Zero.` | Pass |
| `3.5` | `3.5 is Positive.` | `3.5 is Positive.` | Pass |
| `-0.25` | `-0.25 is Negative.` | `-0.25 is Negative.` | Pass |
| `hello` | Invalid number error | `Invalid input: 'hello' is not a valid number.` | Pass |

### 3.4 `Day-04/04_pattern_or_series.py` – Multiplication Table

| Inputs (Number, Limit) | Expected Behavior | Actual Result | Status |
| :---: | :--- | :--- | :---: |
| `5`, *(Enter → default 10)* | Prints `5 x 1 = 5` through `5 x 10 = 50` | Printed 10 formatted rows (`5` to `50`) | Pass |
| `7`, `5` | Prints `7 x 1 = 7` through `7 x 5 = 35` | Printed 5 formatted rows (`7` to `35`) | Pass |
| `-3`, `4` | Prints `-3 x 1 = -3` through `-3 x 4 = -12` | Printed 4 formatted rows (`-3` to `-12`) | Pass |
| `5`, `0` | Rejects non-positive limit | `Invalid input: table limit must be a positive integer.` | Pass |
| `abc`, `5` | Rejects non-integer base | `Invalid input: 'abc' is not a valid integer.` | Pass |
| `5`, `xyz` | Rejects non-integer limit | `Invalid input: 'xyz' is not a valid integer limit.` | Pass |

Sample output for `number = 5`, default limit `10`:
```text
Multiplication Table for 5 (1 to 10):
------------------------------
5 x  1 = 5
5 x  2 = 10
5 x  3 = 15
5 x  4 = 20
5 x  5 = 25
5 x  6 = 30
5 x  7 = 35
5 x  8 = 40
5 x  9 = 45
5 x 10 = 50
```

### 3.5 `Day-04/05_combined_logic.py` – Prime Number Checker

| Input | Expected Output | Actual Output | Status |
| :---: | :--- | :--- | :---: |
| `-5` | Not prime (`<= 1`) | `-5 is NOT a prime number (primes must be greater than 1).` | Pass |
| `0` | Not prime (`<= 1`) | `0 is NOT a prime number (primes must be greater than 1).` | Pass |
| `1` | Not prime (`<= 1`) | `1 is NOT a prime number (primes must be greater than 1).` | Pass |
| `2` | Prime | `2 is a PRIME number.` | Pass |
| `3` | Prime | `3 is a PRIME number.` | Pass |
| `4` | Not prime | `4 is NOT a prime number.` | Pass |
| `17` | Prime | `17 is a PRIME number.` | Pass |
| `18` | Not prime | `18 is NOT a prime number.` | Pass |
| `29` | Prime | `29 is a PRIME number.` | Pass |
| `49` | Not prime (`7 * 7`) | `49 is NOT a prime number.` | Pass |
| `xyz` | Invalid integer error | `Invalid input: 'xyz' is not a valid integer.` | Pass |

---

## 4. Key Edge Cases & Optimizations Applied

- **Zero and negative integers** work consistently across Even/Odd, Number Classification, Multiplication Table, and Prime Checker.
- **Tied values** in Largest of Three use `>=` comparisons and explicitly report when all three inputs are equal.
- **Square-root optimization** in Prime Checker (`while divisor * divisor <= number`) avoids redundant checks and skips even divisors after checking `2`, handling perfect squares such as `49` accurately.
- **Consistent formatting** prints whole-valued floats (e.g., `25.0`) cleanly as `25`.

---

## 5. Evidence Checklist (Day 4)

| Suggested Filename | What to Capture | Status |
| :--- | :--- | :---: |
| `Evidences/Day-04-Even-Odd.png` | Terminal output of `python Day-04/01_even_odd.py` | Uploaded |
| `Evidences/Day-04-Largest-Three.png` | Terminal output of `python Day-04/02_largest_of_three.py` | Uploaded |
| `Evidences/Day-04-Number-Classification.png` | Terminal output of `python Day-04/03_number_check.py` | Uploaded |
| `Evidences/Day-04-Multiplication-Table.png` | Terminal output of `python Day-04/04_pattern_or_series.py` | Uploaded |
| `Evidences/Day-04-Prime-Number.png` | Terminal output of `python Day-04/05_combined_logic.py` | Uploaded |
