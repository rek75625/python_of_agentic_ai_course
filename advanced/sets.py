# Python Sets
# A set in Python is an unordered collection of unique elements. Sets store multiple items
# in a single variable and automatically eliminate duplicates. Unlike lists or tuples, sets
# do not maintain insertion order and cannot contain mutable objects such as lists or
# dictionaries. Sets are particularly useful for membership testing, eliminating duplicates
# from sequences, and performing mathematical set operations such as union, intersection,
# and difference.
#
# Sets are implemented using hash tables, which allows for highly efficient operations,
# especially when working with large data collections.

# Syntax:
# Creating a set using curly braces:
# my_set = {element1, element2, element3}
#
# Creating a set using the set() constructor:
# my_set = set(iterable)
#
# Note: To create an empty set, always use empty_set = set() because {} creates an empty dict.
#
# Parameters:
# - elements: Items of any immutable data type (int, str, float, tuple)
# - iterable: Any iterable object (list, tuple, string, etc.)
#
# Return Value:
# - Returns a set object containing unique, unordered elements from the input.


# ==========================================
# 1. Article Example: Basic Usage of Set
# ==========================================
# This example demonstrates how to create and use a set in Python, and how it
# automatically removes duplicate values.

# Create a set using curly braces
numbers = {1, 2, 3, 4, 5, 2, 3}
print("Unique numbers:", numbers)  # Output: {1, 2, 3, 4, 5}

# Check if an element exists in the set (O(1) fast membership testing)
print("Is 2 in numbers?:", 2 in numbers)  # Output: True
print("Is 10 in numbers?:", 10 in numbers)  # Output: False

# Create a set using the set() constructor with a list
fruits = set(["apple", "banana", "cherry", "apple"])
print("Unique fruits:", fruits)  # Output: {'apple', 'banana', 'cherry'}


# ==========================================
# 2. Suitable Example: Adding & Removing Elements
# ==========================================
languages = {"Python", "JavaScript"}

# .add() inserts a single item
languages.add("Rust")

# .update() adds multiple items from an iterable
languages.update(["Go", "Python"])  # Duplicate 'Python' is ignored

# .discard() removes an item without raising an error if it doesn't exist
languages.discard("Java")
print("\nUpdated languages:", languages)


# ==========================================
# 3. Suitable Example: Mathematical Set Operations
# ==========================================
frontend_devs = {"Alice", "Bob", "Charlie"}
backend_devs = {"Charlie", "David", "Eve"}

# Union (|): All unique developers across both teams
print("\nUnion (all devs):", frontend_devs | backend_devs)

# Intersection (&): Developers who do both frontend and backend
print("Intersection (full-stack):", frontend_devs & backend_devs)

# Difference (-): Developers who only do frontend
print("Difference (frontend only):", frontend_devs - backend_devs)

# Symmetric Difference (^): Developers in one team or the other, but not both
print("Symmetric Difference:", frontend_devs ^ backend_devs)
