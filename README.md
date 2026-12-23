# Functional Treat – Data Analyzer and Transformer

## Project Description
Functional Treat is a simple, menu-driven Python program that allows users to enter numerical data and perform basic data analysis and transformation. It supports both one-dimensional (1D) lists and two-dimensional (2D) nested lists.

## Features
1. Input 1D or 2D data manually.
2. Display a data summary using Python built-in functions.
3. Calculate factorial using recursion.
4. Filter data using a lambda function and `filter()`.
5. Double values using a lambda function and `map()`.
6. Sort data using `sort()` and `sorted()`.
7. Display minimum, maximum, and average using a function that returns multiple values.
8. Demonstrate `*args`, `**kwargs`, docstrings (`__doc__`), and the `global` keyword.

## Requirements
- Python 3.x
- No external libraries are required.

## How to Run
1. Save the Python code in a file named `main.py`.
2. Open the project folder in VS Code or a terminal.
3. Run:

   ```bash
   python main.py
   ```

## Main Menu

```text
Welcome to the Data Analyzer and Transformer Program

Main Menu:
1. Input Data
2. Display Data Summary (Built-in Functions)
3. Calculate Factorial (Recursion)
4. Filter Data by Threshold (Lambda Function)
5. Sort Data
6. Display Dataset Statistics (Return Multiple Values)
7. Exit Program
```

## How to Enter Data

### 1D Array
Choose `1` in the main menu, then choose `1` for a 1D array. Enter numbers separated by spaces.

Example:

```text
34 12 56 78 43 21 90
```

### 2D Array
Choose `1` in the main menu, then choose `2` for a 2D array. Enter the number of rows and then enter each row on a separate line.

Example:

```text
Enter number of rows: 3
Enter row: 34 12 56
Enter row: 78 43 21
Enter row: 90 65 11
```

## Python Concepts Demonstrated

| Python concept | Implementation |
|---|---|
| Built-in functions | `len()`, `min()`, `max()`, `sum()` |
| User-defined functions | Input, summary, filtering, sorting, and calculation functions |
| `*args` | `data_summary(*args)` |
| `**kwargs` | `data_summary(**kwargs)` |
| `__doc__` | Docstrings in each function |
| Recursion | `factorial()` |
| Lambda with `filter()` | `filter_data()` |
| Lambda with `map()` | `double_data()` |
| Global keyword | `update_summary()` |
| Multiple return values | `statistics()` |
| 1D and 2D lists | `input_data()` |
| `sort()` and `sorted()` | `sort_data()` |

## Project Structure

```text
Functional-Treat/
├── main.py
└── README.md
```

## Conclusion
This project demonstrates how Python functions and list operations can be used to build a basic data analyzer and transformer. It provides practical examples of built-in functions, user-defined functions, recursion, lambda functions, sorting, and working with 1D and 2D lists.
