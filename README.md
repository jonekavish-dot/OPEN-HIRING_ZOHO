# Zoho Coding / Hiring Challenges – Week 1 Portfolio

**Challenge:** BIT Open Hiring Challenge – Challenge ID 22  
**Organizer:** Zoho  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Week:** Week 1 (Days 1–5)  
**GitHub Repository:** [`jonekavish-dot/OPEN-HIRING_ZOHO`](https://github.com/jonekavish-dot/OPEN-HIRING_ZOHO)  

---

## 1. Week 1 Objectives

- Measure baseline Python programming and logical reasoning ability (Day 1).
- Verify the existing Python, VS Code, Git, and GitHub environment on Windows 11 (Day 2).
- Practice variables, core data types, user input, type conversion, f-strings, and validation (Day 3).
- Solve five conditional and loop exercises with edge-case handling (Day 4).
- Publish a clean, documented GitHub repository with baseline results (**mandatory weekly deliverable**, Day 5).

---

## 2. Technology Stack

| Tool / Technology | Version |
| :--- | :--- |
| Language | Python `3.14.3` |
| Operating System | Windows 11 (`10.0.26300`) |
| IDE | Visual Studio Code `1.149.0` |
| VS Code Extensions | `ms-python.python`, `ms-python.vscode-pylance`, `ms-python.debugpy`, `ms-python.vscode-python-envs` |
| Version Control | Git `2.53.0.windows.1` |
| Remote Hosting / CLI | GitHub / GitHub CLI `2.93.0` |

---

## 3. Repository Structure

```text
Zoho-Coding-Challenges/
│
├── Day-01/
│   ├── baseline_assessment.md
│   ├── answer_key.md                  # Separate answer key (open after attempting)
│   ├── logical_reasoning.md
│   ├── python_fundamentals.py
│   └── coding_exercises/
│       ├── 01_even_or_odd.py
│       ├── 02_largest_of_three.py
│       ├── 03_sum_of_digits.py
│       ├── 04_reverse_number.py
│       └── 05_prime_checker.py
│
├── Day-02/
│   ├── environment_setup.md
│   └── test_program.py
│
├── Day-03/
│   ├── 01_variables_datatypes.py
│   ├── 02_input_output.py
│   ├── 03_type_conversion.py
│   └── baseline_report.md
│
├── Day-04/
│   ├── 01_even_odd.py
│   ├── 02_largest_of_three.py
│   ├── 03_number_check.py
│   ├── 04_pattern_or_series.py
│   ├── 05_combined_logic.py
│   └── baseline_report.md
│
├── Day-05/
│   ├── github_workflow.md
│   └── baseline_report.md
│
├── Evidences/
│   └── README.md                      # Screenshot checklist (images uploaded manually)
│
├── .gitignore
├── README.md
└── Week-01-Baseline-Report.md
```

---

## 4. Daily Activity Summary

| Day | Focus | Deliverable | Status |
| :-: | :--- | :--- | :---: |
| Day 1 | Programming & Logic Baseline Assessment (50 marks) | Fundamentals script, 5 solved coding exercises (28/28 tests pass), logical reasoning + answer key | Completed (Reference solutions; screenshots pending) |
| Day 2 | Development Environment Setup & Verification | `environment_setup.md`, `test_program.py` | Verified |
| Day 3 | Variables, Data Types & Input/Output | 3 Python scripts + `baseline_report.md` | Completed & Tested |
| Day 4 | Five Conditional & Loop Exercises | 5 Python scripts + `baseline_report.md` | Completed & Tested |
| Day 5 | GitHub Repository & Baseline Results | Git workflow, consolidated report, pushed repo | Published |

For the full consolidated report, see [`Week-01-Baseline-Report.md`](./Week-01-Baseline-Report.md).

---

## 5. How to Execute the Python Programs

Run commands from the repository root (`Zoho-Coding-Challenges/`):

```powershell
# Day 1
python Day-01/python_fundamentals.py
python Day-01/coding_exercises/01_even_or_odd.py

# Day 2
python Day-02/test_program.py

# Day 3
python Day-03/01_variables_datatypes.py
python Day-03/02_input_output.py
python Day-03/03_type_conversion.py

# Day 4
python Day-04/01_even_odd.py
python Day-04/02_largest_of_three.py
python Day-04/03_number_check.py
python Day-04/04_pattern_or_series.py
python Day-04/05_combined_logic.py
```

---

## 6. Evidence Folder

Real execution screenshots are captured manually and stored in [`Evidences/`](./Evidences/).  
See [`Evidences/README.md`](./Evidences/README.md) for the exact 17-file screenshot checklist and privacy reminder. No placeholder or fabricated images are included.

---

## 7. Key Learning Outcomes (Week 1)

- Verified a clean Windows 11 Python + VS Code + Git + GitHub workflow without redundant installs.
- Practiced core Python data types, runtime inspection (`type()`), explicit conversions (`int()`, `float()`, `str()`), f-strings, and defensive input validation (`try/except ValueError`).
- Built and verified conditional and loop solutions covering common edge cases (zero, negatives, ties, decimal numbers, invalid strings, and primality checks up to √n).
- Established structured GitHub version control with clean `.gitignore`, day-wise commits, and honest baseline documentation.
