# Python Assignment 4: Functions, Scope, Modules & Packages

A collection of 50 beginner-friendly Python 3 programs covering built-in functions, the `math` and `random` standard library modules, user-defined functions (including positional, keyword, default, and `*args` parameters), variable scope (`local` and `global`), custom modules, and user-defined packages.

## Overview

- **Total Questions:** 50 (`Q01.py` – `Q50.py`)
- **Python Version:** Python 3.13+ (Python 3)
- **Topics Covered:**
  - **Built-in Functions (Q01–Q05):** `abs()`, `round()`, `pow()`, `max()`, `min()`, `sum()`, `int()`, `float()`, `str()`, `bin()`, `oct()`, `hex()`
  - **Standard `math` Module (Q06–Q10):** `sqrt()`, `factorial()`, `gcd()`, `lcm()`, `sin()`, `cos()`, `tan()`, `ceil()`, `floor()`
  - **User-Defined Functions & Arguments (Q11–Q35):** `def`, `return` values, loops & conditionals in functions, positional arguments, keyword arguments, default arguments, `*args`, multiple return values
  - **Variable Scope (Q36–Q40):** local variables, global variables, variable shadowing, and the `global` keyword
  - **Modules & Packages (Q41–Q50):** creating and importing custom modules (`square_module.py`, `arithmetic_module.py`, `student_marks.py`), `from module import ...`, `from module import *`, module aliases (`import ... as ...`), `random` module, `math` expressions, and a custom package (`mypackage/`)

## Question Index

| # | Question | File |
|---|---|---|
| 01 | Demonstrate the use of `abs()`, `round()` and `pow()` functions | [Q01.py](Q01.py) |
| 02 | Find the maximum and minimum values from a given collection using built-in functions | [Q02.py](Q02.py) |
| 03 | Calculate the sum of elements in a list using `sum()` | [Q03.py](Q03.py) |
| 04 | Demonstrate type conversion using `int()`, `float()` and `str()` | [Q04.py](Q04.py) |
| 05 | Demonstrate the use of `bin()`, `oct()` and `hex()` functions | [Q05.py](Q05.py) |
| 06 | Calculate the square root of a number using the `math` module | [Q06.py](Q06.py) |
| 07 | Calculate the factorial of a number using the `math` module | [Q07.py](Q07.py) |
| 08 | Calculate the GCD and LCM of two numbers using mathematical functions | [Q08.py](Q08.py) |
| 09 | Calculate the value of sine, cosine and tangent for a given angle | [Q09.py](Q09.py) |
| 10 | Demonstrate the use of `ceil()`, `floor()` and `sqrt()` functions | [Q10.py](Q10.py) |
| 11 | Write a user-defined function to display a welcome message | [Q11.py](Q11.py) |
| 12 | Write a function to add two numbers and display their sum | [Q12.py](Q12.py) |
| 13 | Write a function to calculate the area of a circle | [Q13.py](Q13.py) |
| 14 | Write a function to find the square and cube of a given number | [Q14.py](Q14.py) |
| 15 | Write a function to check whether a number is even or odd | [Q15.py](Q15.py) |
| 16 | Write a function to find the greatest among three numbers | [Q16.py](Q16.py) |
| 17 | Write a function to calculate the factorial of a number | [Q17.py](Q17.py) |
| 18 | Write a function to check whether a number is prime | [Q18.py](Q18.py) |
| 19 | Write a function to check whether a string is a palindrome | [Q19.py](Q19.py) |
| 20 | Write a function to reverse a given string | [Q20.py](Q20.py) |
| 21 | Write a function to calculate the sum of digits of a number | [Q21.py](Q21.py) |
| 22 | Write a function to find the largest element in a list | [Q22.py](Q22.py) |
| 23 | Write a function to calculate the average of a list of numbers | [Q23.py](Q23.py) |
| 24 | Write a function to count vowels in a given string | [Q24.py](Q24.py) |
| 25 | Write a function to find the length of a string without using `len()` | [Q25.py](Q25.py) |
| 26 | Write a function that accepts two arguments and returns their product | [Q26.py](Q26.py) |
| 27 | Write a function that accepts three numbers and returns the greatest number | [Q27.py](Q27.py) |
| 28 | Write a function to calculate simple interest using arguments and a `return` statement | [Q28.py](Q28.py) |
| 29 | Write a function to demonstrate positional arguments | [Q29.py](Q29.py) |
| 30 | Write a function to demonstrate keyword arguments | [Q30.py](Q30.py) |
| 31 | Write a function to demonstrate default arguments | [Q31.py](Q31.py) |
| 32 | Write a function to demonstrate variable-length arguments using `*args` | [Q32.py](Q32.py) |
| 33 | Write a function that accepts a list as an argument and returns its largest element | [Q33.py](Q33.py) |
| 34 | Write a function that accepts a string and returns the number of uppercase and lowercase characters | [Q34.py](Q34.py) |
| 35 | Write a function that returns both the sum and product of two numbers | [Q35.py](Q35.py) |
| 36 | Demonstrate the use of local variables inside a function | [Q36.py](Q36.py) |
| 37 | Demonstrate the use of global variables inside a function | [Q37.py](Q37.py) |
| 38 | Demonstrate the difference between local and global variables having the same name | [Q38.py](Q38.py) |
| 39 | Modify a global variable inside a function using the `global` keyword | [Q39.py](Q39.py) |
| 40 | Demonstrate how local variables behave when two different functions use variables with the same name | [Q40.py](Q40.py) |
| 41 | Create a user-defined module (`square_module.py`) to calculate the square of a number and import it | [Q41.py](Q41.py) |
| 42 | Create a module (`arithmetic_module.py`) for addition, subtraction, multiplication and division | [Q42.py](Q42.py) |
| 43 | Import the `math` module and calculate the square root and factorial of a number | [Q43.py](Q43.py) |
| 44 | Demonstrate importing a specific function from a module | [Q44.py](Q44.py) |
| 45 | Demonstrate the use of `from module import *` | [Q45.py](Q45.py) |
| 46 | Demonstrate importing a module using an alias | [Q46.py](Q46.py) |
| 47 | Use the `random` module to generate five random integers | [Q47.py](Q47.py) |
| 48 | Use the `math` module to calculate the value of a mathematical expression | [Q48.py](Q48.py) |
| 49 | Create a user-defined module (`student_marks.py`) for student marks calculation and use it | [Q49.py](Q49.py) |
| 50 | Create a user-defined package (`mypackage/`) with two modules and import functions from both | [Q50.py](Q50.py) |

## How to Run

Make sure you run programs **from inside the `Python-Assignment-4` directory** so Python can locate the user-defined modules (`square_module.py`, `arithmetic_module.py`, `student_marks.py`) and the `mypackage/` package:

```powershell
cd Python-Assignment-4
python Q01.py
```

For module and package questions:
- `Q41.py` imports `square_module.py`
- `Q42.py` imports `arithmetic_module.py`
- `Q49.py` imports `student_marks.py`
- `Q50.py` imports `mypackage.number_utils` and `mypackage.text_utils` from `mypackage/`

## Repository Structure

```text
Python-Assignment-4/
├── .gitignore
├── README.md
├── Q01.py ... Q50.py
├── square_module.py
├── arithmetic_module.py
├── student_marks.py
└── mypackage/
    ├── __init__.py
    ├── number_utils.py
    └── text_utils.py
```
