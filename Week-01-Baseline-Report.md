# Week 1 Consolidated Baseline Report

**BIT Open Hiring Challenge – Challenge ID 22: Zoho Coding / Hiring Challenges**

---

## 1. Title and Challenge Details

| Field | Details |
| :--- | :--- |
| Challenge Name | BIT Open Hiring Challenge – Zoho Coding / Hiring Challenges |
| Challenge ID | `22` |
| Organizer | Zoho |
| Domain | Domain 2 – Software Development & Cloud Technologies |
| Week Covered | Week 1 (Days 1–5) |
| Primary Language | Python (`3.14.3`) |
| GitHub Account | `jonekavish-dot` |
| GitHub Repository | `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO` *(local folder: `Zoho-Coding-Challenges`)* |
| Report Date | `2026-12-28` |

---

## 2. Week 1 Objective

Build a structured, reproducible Python coding repository on GitHub and record honest baseline results across fundamentals, environment verification, variables/data types/I/O, conditionals/loops, and version control.

**Mandatory Weekly Deliverable:** Create a GitHub repository and record baseline results.

---

## 3. Development Environment

| Component | Verified Value |
| :--- | :--- |
| Operating System | Windows 11 (`Windows-11-10.0.26300-SP0`) |
| Python Version | `Python 3.14.3` (`MSC v.1944 64 bit (AMD64)`) |
| Python Executable | `C:\Users\KAVISH\AppData\Local\Python\pythoncore-3.14-64\python.exe` |
| IDE | Visual Studio Code `1.149.0` |
| Python Extensions | `ms-python.python@2026.14.0`, `ms-python.vscode-pylance@2026.4.1`, `ms-python.debugpy@2026.6.0`, `ms-python.vscode-python-envs@1.46.0` |
| Git | `git version 2.53.0.windows.1` (default branch: `main`, credential helper: `manager`) |
| GitHub CLI | `gh version 2.93.0` (authenticated as `jonekavish-dot`, HTTPS/keyring) |

Full details: [`Day-02/environment_setup.md`](./Day-02/environment_setup.md)

---

## 4. Day 1 – Baseline Assessment

Completed a 50-mark beginner-friendly baseline assessment with all answers, explanations, and Python implementations filled in as verified reference solutions:

- **Section A – Python Fundamentals (10 marks):** [`Day-01/baseline_assessment.md`](./Day-01/baseline_assessment.md) and runnable script [`Day-01/python_fundamentals.py`](./Day-01/python_fundamentals.py) covering variables/data types, arithmetic operators, floor division/modulus, string operations, and input/output (10/10 answered).
- **Section B – Coding Exercises (25 marks):** Five completed and verified Python solutions in `Day-01/coding_exercises/`:
  - `01_even_or_odd.py` — 5/5 passed
  - `02_largest_of_three.py` — 5/5 passed
  - `03_sum_of_digits.py` — 5/5 passed
  - `04_reverse_number.py` — 5/5 passed
  - `05_prime_checker.py` — 8/8 passed
- **Section C – Logical Reasoning (15 marks):** [`Day-01/logical_reasoning.md`](./Day-01/logical_reasoning.md) covering number series, odd one out, alphabetical coding, direction sense, and logical deduction (5/5 answered with step-by-step reasoning).
- **Separate Answer Key:** [`Day-01/answer_key.md`](./Day-01/answer_key.md).

**Status:** All 20 questions and 5 coding exercises completed and verified (`28/28` Day 1 coding test cases passed). Personal timed self-attempt score remains marked `[Pending]` rather than fabricated.

---

## 5. Day 2 – Environment Setup

Verified existing local tooling without unnecessary reinstallation and executed [`Day-02/test_program.py`](./Day-02/test_program.py).

Actual output:
```text
=======================================================
ZOHO CHALLENGE - DAY 2: ENVIRONMENT VERIFICATION
=======================================================
Python Version : 3.14.3
Executable     : C:\Users\KAVISH\AppData\Local\Python\pythoncore-3.14-64\python.exe
Operating Sys  : Windows 11
-------------------------------------------------------
Sample List    : [1, 2, 3, 4, 5]
Sum of List    : 15
Status         : Python environment is working correctly!
=======================================================
```

**Status:** Verified with zero blocking issues.

---

## 6. Day 3 – Variables, Data Types, and Input/Output

Created and tested three Python programs demonstrating all 10 required concepts:

| File | Concepts Demonstrated | Valid Test | Invalid / Edge Test |
| :--- | :--- | :---: | :---: |
| [`Day-03/01_variables_datatypes.py`](./Day-03/01_variables_datatypes.py) | `str`, `int`, `float`, `bool`, `type()`, reassignment, division type | Pass | Dynamic typing verified |
| [`Day-03/02_input_output.py`](./Day-03/02_input_output.py) | `input()`, f-strings, retry validation (non-empty text, positive int, 0–100 float) | Pass | Empty, non-int, negative, out-of-range, non-float rejected |
| [`Day-03/03_type_conversion.py`](./Day-03/03_type_conversion.py) | `int()`, `float()`, `str()`, truncation, `try/except ValueError` | Pass | Non-numeric string handled cleanly |

Full report and verbatim outputs: [`Day-03/baseline_report.md`](./Day-03/baseline_report.md)

---

## 7. Day 4 – Conditional and Loop Exercises

Implemented and tested five programs covering `if`/`elif`/`else`, `for`, and `while` loops:

| # | Exercise | File | Key Edge Cases Tested | Result |
| :-: | :--- | :--- | :--- | :---: |
| 1 | Even or Odd | [`Day-04/01_even_odd.py`](./Day-04/01_even_odd.py) | `0`, `-4`, `-9`, `abc` | Pass (6/6) |
| 2 | Largest of Three | [`Day-04/02_largest_of_three.py`](./Day-04/02_largest_of_three.py) | Negatives, 2-way tie, 3-way tie, floats, `x` | Pass (6/6) |
| 3 | Number Classification | [`Day-04/03_number_check.py`](./Day-04/03_number_check.py) | `0`, decimals, negative float, `hello` | Pass (6/6) |
| 4 | Multiplication Table | [`Day-04/04_pattern_or_series.py`](./Day-04/04_pattern_or_series.py) | Default limit `10`, negative base, limit `0`, non-int | Pass (6/6) |
| 5 | Prime Number Checker | [`Day-04/05_combined_logic.py`](./Day-04/05_combined_logic.py) | `-5`, `0`, `1`, `2`, `3`, `4`, `17`, `18`, `29`, `49`, `xyz` | Pass (11/11) |

Full report and test-case tables: [`Day-04/baseline_report.md`](./Day-04/baseline_report.md)

---

## 8. Day 5 – GitHub Workflow

Initialized Git on `main`, configured remote `origin` (`https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO.git`), added `.gitignore`, and committed work incrementally by day:

| Commit Hash | Message |
| :--- | :--- |
| `6b6722f` | `Complete Day 1 Python and logic baseline assessment` |
| `89d3a65` | `Verify Python development environment` |
| `21c22da` | `Complete Python variables and input output exercises` |
| `942b003` | `Complete conditional and loop programming exercises` |
| *Final commit* | `Finalize Zoho Week 1 baseline repository` *(see `git log --oneline` after push)* |

Workflow guide: [`Day-05/github_workflow.md`](./Day-05/github_workflow.md)

---

## 9. Assessment Results (Day 1)

> All answers and Python coding solutions are completed and verified as reference solutions (`50 / 50`). Personal timed self-attempt time and score are left `[Pending]` rather than fabricated.

| Section | Max Marks | Completed | Reference Verified | Personal Timed Score |
| :--- | :---: | :---: | :---: | :---: |
| Section A – Python Fundamentals | 10 | 10 / 10 | 10 / 10 | `[Pending]` |
| Section B – Coding Exercises | 25 | 5 / 5 (28/28 tests pass) | 25 / 25 | `[Pending]` |
| Section C – Logical Reasoning | 15 | 5 / 5 | 15 / 15 | `[Pending]` |
| **Total** | **50** | **20 / 20** | **50 / 50 (100%)** | **`[Pending] / 50`** |

---

## 10. Skills Acquired

- Verifying Python, VS Code extensions, Git, and GitHub CLI setup on Windows 11.
- Working with core Python data types (`int`, `float`, `str`, `bool`) and runtime type checks (`type()`).
- Safe user input handling, type conversion (`int()`, `float()`, `str()`), and f-string formatting.
- Writing readable conditional (`if`/`elif`/`else`) and loop (`for`/`while`) logic with input validation.
- Structuring a clean GitHub portfolio with `.gitignore` and day-wise commit history.

---

## 11. Challenges Encountered

| Challenge | Observation | Resolution |
| :--- | :--- | :--- |
| Multiple `python.exe` entries on Windows | Both WindowsApps alias and Python install binary appear in `where.exe python`. | Confirmed via `sys.executable` that `python` resolves to Python `3.14.3` (`pythoncore-3.14-64\python.exe`). |
| Local vs remote repository naming | Prompt specified `Zoho-Coding-Challenges`; actual GitHub repo provided is `OPEN-HIRING_ZOHO`. | Kept local folder `Zoho-Coding-Challenges/` and connected remote `origin` directly to `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO.git`. |
| System vs user Git default branch | System Git config defaults to `master`, user config sets `main`. | Verified local repository initializes cleanly on `main`. |

---

## 12. Overall Baseline Assessment

- **Environment Readiness:** Complete and verified (`Python 3.14.3`, VS Code `1.149.0`, Git `2.53.0`, GitHub CLI `2.93.0`).
- **Implementation Readiness (Days 1–4):** All 15 Python scripts pass syntax validation and normal/edge/invalid input tests (`28/28` Day 1 tests + `35/35` Day 4 tests + Day 2 & Day 3 verification).
- **Day 1 Assessment Reference Solutions:** Complete (`50 / 50` verified); personal timed score `[Pending]` until replaced with an independent attempt.
- **Evidence Screenshots:** `22 / 22 uploaded` (all Days 1–5 screenshots captured manually and pushed to GitHub).

---

## 13. Evidence Index

| Day | Filename | Status |
| :-: | :--- | :---: |
| Day 1 | `Evidences/Day-01-Baseline-Assessment-Part1.png` | Uploaded |
| Day 1 | `Evidences/Day-01-Baseline-Assessment-Part2.png` | Uploaded |
| Day 1 | `Evidences/Day-01-Baseline-Assessment-Part3.png` | Uploaded |
| Day 1 | `Evidences/Day-01-Python-Fundamentals.png` | Uploaded |
| Day 1 | `Evidences/Day-01-Logical-Reasoning-Part1.png` | Uploaded |
| Day 1 | `Evidences/Day-01-Logical-Reasoning-Part2.png` | Uploaded |
| Day 2 | `Evidences/Day-02-Python-Version.png` | Uploaded |
| Day 2 | `Evidences/Day-02-VSCode-Environment.png` | Uploaded |
| Day 2 | `Evidences/Day-02-Test-Program.png` | Uploaded |
| Day 3 | `Evidences/Day-03-Variables-DataTypes.png` | Uploaded |
| Day 3 | `Evidences/Day-03-Input-Output.png` | Uploaded |
| Day 3 | `Evidences/Day-03-Type-Conversion.png` | Uploaded |
| Day 4 | `Evidences/Day-04-Even-Odd.png` | Uploaded |
| Day 4 | `Evidences/Day-04-Largest-Three.png` | Uploaded |
| Day 4 | `Evidences/Day-04-Number-Classification.png` | Uploaded |
| Day 4 | `Evidences/Day-04-Multiplication-Table.png` | Uploaded |
| Day 4 | `Evidences/Day-04-Prime-Number.png` | Uploaded |
| Day 5 | `Evidences/Day-05-Git-Commit-Push.png` | Uploaded |
| Day 5 | `Evidences/Day-05-GitHub-Repository.png` | Uploaded |
| Day 5 | `Evidences/Day-05-Week-01-Baseline-Report-Part1.png` | Uploaded |
| Day 5 | `Evidences/Day-05-Week-01-Baseline-Report-Part2.png` | Uploaded |
| Day 5 | `Evidences/Day-05-Week-01-Baseline-Report-Part3.png` | Uploaded |

See [`Evidences/README.md`](./Evidences/README.md) for capture guidelines.

---

## 14. Conclusion

The Week 1 codebase, Day 1 reference answers and verified coding solutions, environment verification, Day 3 and Day 4 tested Python exercises, all **22 / 22** Days 1–5 screenshots, structured documentation, and GitHub repository workflow are complete and published at `https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO`.

*(Optional)* Replace the `[Pending]` personal timed score fields in `Day-01/baseline_assessment.md` if you record an independent timed attempt.
