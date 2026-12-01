# <!-- Python notes formatting | Python list comprehensions with code examples -->
# Python List Comprehensions
"""
# List comprehensions create lists concisely by applying an expression to each item in an iterable,
# with optional filtering based on a condition.
# They are often more readable and concise than traditional loops, making them a preferred method for list creation in Python.
# A list comprehension includes an expression, a for clause, and optionally an if clause for filtering elements.

# Syntax
# [expression for item in iterable if condition]
# - expression: The expression or transformation to apply to each item in the iterable.
# - item: The current element from the iterable.
# - iterable: The collection (such as a list, range, or string) to iterate over.
# - condition (Optional): A filter that only includes elements satisfying the condition.
"""

# ==============================================================================
# Core Examples
# ==============================================================================

# Example 1: Basic List Comprehension
# The following list comprehension generates a list of squares for the numbers 0 through 4:
squares = [x ** 2 for x in range(5)]
print("Example 1 - Squares:", squares)
# Output: [0, 1, 4, 9, 16]


# Example 2: List Comprehension with a Condition
# This example generates a list of even squares for the numbers 0 through 9:
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
print("Example 2 - Even squares:", even_squares)
# Output: [0, 4, 16, 36, 64]


# Example 3: List Comprehension with Multiple Loops
# Multiple for loops can also be used in a list comprehension.
# The below example creates a list of pairs (tuples) from two ranges:
pairs = [(x, y) for x in range(3) for y in range(3)]
print("Example 3 - Pairs:", pairs)
# Output: [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]


# ==============================================================================
# More Possible Examples of List Comprehensions
# ==============================================================================

# Example 4: Using if-else (Ternary Conditional Expression) Inside a List Comprehension
# Note: When using if-else to transform every item, place it BEFORE the 'for' keyword.
numbers = [1, 2, 3, 4, 5, 6]
labels = ["Even" if n % 2 == 0 else "Odd" for n in numbers]
print("Example 4 - If-else labels:", labels)
# Output: ['Odd', 'Even', 'Odd', 'Even', 'Odd', 'Even']


# Example 5: Multiple Filtering Conditions (Using 'and' or Chained 'if' Clauses)
# Numbers between 1 and 30 that are divisible by both 2 and 3:
div_by_2_and_3 = [n for n in range(1, 31) if n % 2 == 0 if n % 3 == 0]
print("Example 5 - Divisible by 2 and 3:", div_by_2_and_3)
# Output: [6, 12, 18, 24, 30]


# Example 6: String Manipulation & Cleaning
raw_names = ["  alice ", "BOB", "  Charlie  ", "diana"]
clean_names = [name.strip().title() for name in raw_names]
print("Example 6 - Cleaned names:", clean_names)
# Output: ['Alice', 'Bob', 'Charlie', 'Diana']

# Extracting vowels from a sentence:
sentence = "List comprehensions are concise!"
vowels = [ch.lower() for ch in sentence if ch.lower() in "aeiou"]
print("Example 6b - Vowels:", vowels)


# Example 7: Flattening a 2D Nested List (Matrix) into a 1D List
matrix = [[1,2,3],[4,5,6],[7, 8, 9]]
flattened = [num for row in matrix for num in row]
print("Example 7 - Flattened matrix:", flattened)
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]


# Example 8: Nested List Comprehensions (Creating or Transposing a 2D Matrix)
# Creating a 3x3 identity matrix:
identity_matrix = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
print("Example 8a - Identity matrix:", identity_matrix)
# Output: [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

# Transposing rows and columns of a matrix:
transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print("Example 8b - Transposed matrix:", transposed)
# Output: [[1, 4, 7], [2, 5, 8], [3, 6, 9]]


# Example 9: Calling Functions Inside a List Comprehension
def apply_tax(price):
  return round(price * 1.15, 2)

prices = [10.0, 25.0, 40.0, 5.0]
taxed_prices = [apply_tax(p) for p in prices if p >= 10.0]
print("Example 9 - Taxed prices (>= 10):", taxed_prices)
# Output: [11.5, 28.75, 46.0]


# Example 10: Filtering Dictionaries / Lists of Objects
students = [
  {"name": "Ali", "score": 92},
  {"name": "Sara", "score": 74},
  {"name": "Zain", "score": 88},
  {"name": "Omar", "score": 65}
]
honor_students = [s["name"] for s in students if s["score"] >= 85]
print("Example 10 - Honor students:", honor_students)
# Output: ['Ali', 'Zain']


# Example 11: Using zip() in a List Comprehension
first_names = ["Ayesha", "Bilal", "Hina"]
last_names = ["Khan", "Ahmed", "Malik"]
full_names = [f"{first} {last}" for first, last in zip(first_names, last_names)]
print("Example 11 - Full names:", full_names)
# Output: ['Ayesha Khan', 'Bilal Ahmed', 'Hina Malik']


# Example 12: Using enumerate() in a List Comprehension
tasks = ["Write code", "Run tests", "Commit changes"]
numbered_tasks = [f"{idx}. {task}" for idx, task in enumerate(tasks, start=1)]
print("Example 12 - Numbered tasks:", numbered_tasks)
# Output: ['1. Write code', '2. Run tests', '3. Commit changes']


# Example 13: Using the Walrus Operator (:=) in a List Comprehension (Python 3.8+)
# Avoids calling an expensive function twice (once in 'if' and once in the expression).
def compute_value(x):
  return x * 3 + 1

results = [val for x in range(6) if (val := compute_value(x)) > 10]
print("Example 13 - Walrus operator results:", results)
# Output: [13, 16]


# Bonus: Related Comprehension Types (Dictionary & Set Comprehensions)
# Dictionary comprehension:
square_map = {x: x ** 2 for x in range(1, 6)}
print("Bonus - Dict comprehension:", square_map)
# Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Set comprehension (automatically removes duplicates):
unique_lengths = {len(word) for word in ["apple", "banana", "pear", "kiwi", "plum"]}
print("Bonus - Set comprehension:", unique_lengths)
# Output: {4, 5, 6}
