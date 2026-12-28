# Day 1 – Answer Key & Evaluation Rubric

> **⚠️ Stop!** Only open this file **after** you have completed and recorded your answers in `baseline_assessment.md`, `logical_reasoning.md`, and `coding_exercises/`.

---

## Section A – Python Fundamentals (10 Marks)

| Question | Topic | Correct Answer | Brief Explanation |
| :---: | :--- | :--- | :--- |
| Q1 | Data Types | `<class 'float'>` | `3.14` has a decimal point, so Python treats it as a `float`. |
| Q2 | Variable Naming | `(c) total_marks` | Identifiers cannot start with a digit (`2value`), contain hyphens (`user-name`), or be reserved keywords (`class`). |
| Q3 | Operator Precedence | `14` | Multiplication (`*`) has higher precedence than addition (`+`): `2 + 12 = 14`. |
| Q4 | Exponentiation | `13` | `**` binds tighter than `+`: `2 ** 3 = 8`, then `8 + 5 = 13`. |
| Q5 | Floor Division | `3` | `//` returns the integer quotient discarding the remainder (`17 = 5 * 3 + 2`). |
| Q6 | Modulus | `2` | `%` returns the remainder after division (`17 = 5 * 3 + 2`). |
| Q7 | String Operators | `ZohoZoho!` | `*` repeats the string twice and `+` concatenates `"!"`. |
| Q8 | String Slicing | `yth` | Slice `[1:4]` includes indices `1, 2, 3` (`y`, `t`, `h`) and excludes index `4`. |
| Q9 | `input()` Return Type | `str` (`<class 'str'>`) | `input()` always reads user input as a string. |
| Q10 | Type Error | `TypeError` | You cannot add an `int` (`1`) to a `str` (`"20"`) without converting using `int(age)`. |

---

## Section B – Coding Exercises (Reference Solutions – 25 Marks)

### 1. Even or Odd (`coding_exercises/01_even_or_odd.py`)
```python
def check_even_or_odd(number: int) -> str:
    return "Even" if number % 2 == 0 else "Odd"
```
**Key checks:** `0` is `Even`, `-4` is `Even`, `-7` is `Odd`, `10` is `Even`.

### 2. Largest of Three Numbers (`coding_exercises/02_largest_of_three.py`)
```python
def largest_of_three(a: float, b: float, c: float) -> float:
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c
```
**Key checks:** All distinct, negative values (`-5, -2, -9 -> -2`), ties (`7, 7, 3 -> 7`).

### 3. Sum of Digits (`coding_exercises/03_sum_of_digits.py`)
```python
def sum_of_digits(number: int) -> int:
    n = abs(number)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
```
**Key checks:** `1234 -> 10`, `0 -> 0`, `-405 -> 9`.

### 4. Reverse a Number (`coding_exercises/04_reverse_number.py`)
```python
def reverse_number(number: int) -> int:
    sign = -1 if number < 0 else 1
    n = abs(number)
    reversed_num = 0
    while n > 0:
        reversed_num = reversed_num * 10 + (n % 10)
        n //= 10
    return sign * reversed_num
```
**Key checks:** `1234 -> 4321`, `1200 -> 21`, `0 -> 0`, `-45 -> -54`.

### 5. Prime Number Checker (`coding_exercises/05_prime_checker.py`)
```python
def is_prime(number: int) -> bool:
    if number <= 1:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True
```
**Key checks:** `-5 -> False`, `0 -> False`, `1 -> False`, `2 -> True`, `17 -> True`, `18 -> False`, `29 -> True`.

---

## Section C – Logical Reasoning (15 Marks)

| Question | Topic | Correct Answer | Explanation |
| :---: | :--- | :--- | :--- |
| Q1 | Number Series | `127` | Each term equals `previous * 2 + 1` (differences double: `+4, +8, +16, +32, +64`; `63 + 64 = 127`). |
| Q2 | Odd One Out | `HTML` | `HTML` is a markup language; Python, Java, C++, and C# are general-purpose programming languages. |
| Q3 | Alphabetical Coding | `MPHJD` | Each letter shifts forward by **+1** in the alphabet: `L→M, O→P, G→H, I→J, C→D`. |
| Q4 | Direction Sense | `8 km, East` | North 6 km → East 8 km → South 6 km cancels out the vertical displacement, leaving `8 km East` of point A. |
| Q5 | Logical Deduction | `(c) Only Conclusion III follows` | Since all developers are inside the problem-solvers set, some problem solvers must be developers (III). Conclusions I and II are not guaranteed. |

---

## Total Score Reference

- Section A: 10 marks
- Section B: 25 marks (5 × 5 marks)
- Section C: 15 marks (5 × 3 marks)
- **Grand Total:** 50 marks
