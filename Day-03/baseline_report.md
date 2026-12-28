# Day 3 – Variables, Data Types, and Input/Output Baseline Report

**Challenge:** BIT Open Hiring Challenge – Challenge ID 22 (Zoho Coding / Hiring Challenges)  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Week:** 1 (Day 3 of 5)  
**Verification Date:** `2026-12-28`  
**Python Version:** `Python 3.14.3`  

---

## 1. Objective

Learn and demonstrate core Python building blocks needed for coding assessments: variables, primitive data types, runtime type checking, user input, explicit type conversion, formatted output with f-strings, and basic input validation.

---

## 2. Concepts Covered

| # | Concept | Demonstrated In |
| :-: | :--- | :--- |
| 1 | Variable declaration and assignment | `01_variables_datatypes.py` |
| 2 | Integer (`int`) data type | `01_variables_datatypes.py`, `02_input_output.py`, `03_type_conversion.py` |
| 3 | Float (`float`) data type | `01_variables_datatypes.py`, `02_input_output.py`, `03_type_conversion.py` |
| 4 | String (`str`) data type | `01_variables_datatypes.py`, `02_input_output.py`, `03_type_conversion.py` |
| 5 | Boolean (`bool`) data type | `01_variables_datatypes.py` |
| 6 | Type checking using `type()` | `01_variables_datatypes.py`, `03_type_conversion.py` |
| 7 | User input using `input()` | `02_input_output.py`, `03_type_conversion.py` |
| 8 | Type conversion using `int()`, `float()`, `str()` | `03_type_conversion.py` |
| 9 | Formatted output using f-strings | All three programs |
| 10 | Basic input validation (`strip()`, range checks, `try/except ValueError`) | `02_input_output.py`, `03_type_conversion.py` |

---

## 3. Programs and Verified Execution Results

### 3.1 `Day-03/01_variables_datatypes.py`

Demonstrates `str`, `int`, `float`, `bool`, `type()`, dynamic reassignment, and division expression result type (`float`).

**Actual Output:**
```text
============================================================
DAY 3 - VARIABLES AND CORE DATA TYPES
============================================================
Candidate Name : Kavish | Type: <class 'str'>
Challenge ID   : 22 | Type: <class 'int'>
Mock Score (%) : 84.5 | Type: <class 'float'>
Week 1 Active  : True | Type: <class 'bool'>

--- Dynamic Typing Demonstration ---
Before reassignment : 25 (int)
After reassignment  : 25% complete (str)

--- Expression Result Type ---
Completed 4/5 -> 80.0% (float)
============================================================
```

### 3.2 `Day-03/02_input_output.py`

Demonstrates interactive `input()`, retry-based input validation for non-empty text, positive integer, and percentage range (`0–100`), plus f-string formatted summary output.

**Test Case 1 – Valid Inputs (`Kavish`, `5`, `88.5`, `Python`):**
```text
--- Formatted Practice Summary ---
Student Name     : Kavish
Primary Language : Python
Problems Solved  : 5
Target Accuracy  : 88.50%
Input Status     : All fields validated successfully.
```

**Test Case 2 – Invalid Inputs Followed by Valid Inputs:**
- Empty name `""` → rejected (`Invalid input: value cannot be empty. Please try again.`)
- Non-integer `"abc"` → rejected (`Invalid input: 'abc' is not a valid whole number.`)
- Negative integer `"-3"` → rejected (`Invalid input: please enter a positive whole number.`)
- Out-of-range float `"150"` → rejected (`Invalid input: percentage must be between 0 and 100.`)
- Non-numeric float `"xyz"` → rejected (`Invalid input: 'xyz' is not a valid decimal number.`)
- Valid fallback inputs (`Kavish`, `4`, `92.25`, `Python`) → accepted and formatted cleanly.

### 3.3 `Day-03/03_type_conversion.py`

Demonstrates explicit conversions with `int()`, `float()`, and `str()`, shows truncation of float-to-int, verifies types before and after conversion, and handles invalid string-to-number conversion gracefully using `try/except ValueError`.

**Test Case 1 – Valid Interactive Inputs (`12`, `3.5`):**
```text
--- Built-in Type Conversion Examples ---
'42' (str) -> int() -> 42 (int)
'199.75' (str) -> float() -> 199.75 (float)
199.75 (float) -> int() -> 199 (int) [decimal truncated]
95 (int) -> str() -> '95' (str) | Message: Score recorded: 95/100

--- Interactive Safe Conversion ---
Enter a whole number (int): Enter a decimal number (float): Raw types from input() -> first: str, second: str
Converted values       -> 12 (int), 3.5 (float)
Sum (numeric)          -> 15.5 (float)
Sum (as string)        -> '15.5' (str)
Concatenated message   -> Total is 15.5
```

**Test Case 2 – Invalid Interactive Input (`abc`, `3.5`):**
```text
Conversion Error: could not convert input to number (invalid literal for int() with base 10: 'abc').
```

---

## 4. Test Summary

| Program | Valid Case | Invalid / Edge Case | Syntax Check | Result |
| :--- | :---: | :---: | :---: | :---: |
| `01_variables_datatypes.py` | Passed | Dynamic reassignment & division type verified | OK | Passed |
| `02_input_output.py` | Passed | Empty string, non-int, negative, out-of-range, non-float rejected | OK | Passed |
| `03_type_conversion.py` | Passed | Non-numeric string caught cleanly via `ValueError` | OK | Passed |

---

## 5. Key Learning Outcomes

- Python variables are dynamically typed; `type()` inspects the current object's type at runtime.
- `input()` always returns a `str`, so arithmetic requires explicit conversion via `int()` or `float()`.
- Converting a `float` to `int` truncates the decimal part rather than rounding.
- Combining `try/except ValueError` with clear range checks prevents crashes on malformed user input.
- F-strings (`f"{value:.2f}"`) produce clean, readable output compared to manual string concatenation.

---

## 6. Evidence Checklist (Day 3)

| Suggested Filename | What to Capture | Status |
| :--- | :--- | :---: |
| `Evidences/Day-03-Variables-DataTypes.png` | Terminal output of `python Day-03/01_variables_datatypes.py` | Uploaded |
| `Evidences/Day-03-Input-Output.png` | Terminal output of `python Day-03/02_input_output.py` | Uploaded |
| `Evidences/Day-03-Type-Conversion.png` | Terminal output of `python Day-03/03_type_conversion.py` | Uploaded |
