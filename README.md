# DSA with Python

A collection of Python solutions and practice exercises for learning data structures, algorithms, and common coding-interview problem-solving patterns.

The repository uses individual Python scripts, with each file focusing on a small problem or implementation that can be run and reviewed independently.

## Topics Covered

Based on the solutions currently in the repository:

- **Arrays and strings:** Two Sum, 3Sum, maximum subarray, stock profit, removing elements, duplicate handling, and palindrome problems.
- **Hashing and counting:** Frequency counting and lookup-based solutions.
- **Two pointers and sliding windows:** Pair/triplet search, sorted-array operations, and substring problems.
- **Linked lists:** Linked-list reversal.
- **Stack-based problems:** Valid parentheses.
- **Dynamic programming:** Climbing stairs and related sequence exercises.
- **Math problems:** Prime and square-related exercises.
- **General problem solving:** Sorting, searching, and array manipulation.

This is an evolving practice repository; not every topic has a complete set of solutions yet.

## Language and Requirements

- Python 3
- No third-party packages are required for the current scripts or tests.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/thewizlaw/dsa-with-python.git
cd dsa-with-python
```

### 2. Check Python

```bash
python3 --version
```

### 3. Run a solution

Run a script directly from the repository root. For example:

```bash
python3 twosum.py
python3 3sum.py
python3 valid_para.py
python3 climbing.py
```

Some files include sample inputs and print a result when executed. Other files define methods intended to be used with a problem-specific class or test harness.

## Running Tests

The project includes a small test suite using Python's built-in `unittest` framework. From the repository root, run:

```bash
python3 -m unittest discover -s tests -v
```

The tests cover representative cases for Two Sum, Valid Parentheses, and Climbing Stairs. No additional test dependencies are needed.

## Selected Solutions

| File | Problem / concept |
|---|---|
| twosum.py | Two Sum |
| 3sum.py | Three Sum |
| max_subarray.py | Maximum subarray |
| stock.py | Stock profit |
| longest_substring.py | Longest substring |
| rev_linklist.py | Reverse a linked list |
| valid_para.py | Valid parentheses |
| climbing.py | Climbing stairs |

## Approach

The goal is to practice understanding problem-solving patterns, implementing them in Python, and improving solutions over time. Solutions are kept small and independent to make experimentation straightforward.

## Contributing

This is primarily a personal learning repository. Suggestions, corrections, and alternative approaches are welcome through GitHub issues or pull requests.

## License

No license file is currently included in this repository.
