# MathDojo - Python Assignment

This project demonstrates core Object-Oriented Programming (OOP) concepts in Python, specifically focusing on **Method Chaining** and handling a **variable number of arguments** using the `*args` syntax.

## Objectives
* **Class Creation:** Defining a class and initializing its attributes.
* **Method Chaining:** Implementing `return self` to allow multiple method calls in a single line.
* **Flexible Functions:** Utilizing `*nums` to handle an indefinite number of arguments dynamically.

## Implementation Details
The `MathDojo` class includes:
* `add(num, *nums)`: Adds the first number and all subsequent arguments to the `result`.
* `subtract(num, *nums)`: Subtracts the first number and all subsequent arguments from the `result`.
* `result`: An attribute that stores the cumulative value of all operations.

## Example Usage
```python
md = MathDojo()
result = md.add(2).add(2, 5, 1).subtract(3, 2).result
# result = 5