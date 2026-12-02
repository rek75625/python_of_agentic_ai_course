# a, b, c = 1, 2, 3

# # Assigning the same value to multiple variables at once
# # Valid variable names:
# my_var = 1
# _myvar = 2
# myVar3 = 3
# MAX_CONNECTIONS = 100  # Constant naming convention

# # Case sensitivity demonstration:
# num = 10
# Num = 20
# NUM = 30

# print("\n--- 4. Naming Conventions & Case Sensitivity ---")
# print("Valid vars:", my_var, _myvar, myVar3, "| Constant:", MAX_CONNECTIONS)
# print("Case-sensitive vars (num, Num, NUM):", num, Num, NUM)

# swap_x = 10
# swap_y = 20

# swap_x, swap_y = swap_y, swap_x

# print("\n--- 6. Swapping Variables ---")
# print("swap_x =", swap_x)  # Output: swap_x = 20
# print("swap_y =", swap_y)  # Output: swap_y = 10

# x = 10
# y = x  # y references the exact same integer object as x 

# print(f"Initial -> x={x} (id: {id(x)}), y={y} (id: {id(y)})")
# print("Do x and y point to the same object?:", x is y)  # True

# x = x + 5
# print(f"After x += 5 -> x={x} (id: {id(x)}), y={y} (id: {id(y)})")
# print("Do x and y still point to the same object?:", x is y)  # False

# Strings behave the exact same way
# greeting = "Hello"
# print(f"\nOriginal string: '{greeting}' (id: {id(greeting)})")
# greeting += " World"  # Creates a new string object
# print(f"Modified string: '{greeting}' (id: {id(greeting)})")

# list_a = [1, 2, 3]
# list_b = list_a  # Aliasing: list_b points to the EXACT same list in memory

# print(f"Initial -> list_a={list_a} (id: {id(list_a)})")
# print(f"Initial -> list_b={list_b} (id: {id(list_b)})")

# import copy

# print("\n--- 4. Copying Mutable Objects Safely ---")

# original = [[1, 2], [3, 4]]

# # Shallow copy: copies outer list, but inner lists still share references
# shallow = original.copy()

# # Deep copy: recursively copies everything so nothing is shared
# deep = copy.deepcopy(original)

# original[0][0] = 999  # Mutate an inner nested element

# print("Original:", original)  # [[999, 2], [3, 4]]
# print("Shallow: ", shallow)  # [[999, 2], [3, 4]] <-- Affected!
# print("Deep:    ", deep)  # [[1, 2], [3, 4]]   <-- Completely independent!

# def modify_data(num, items):
#     num += 100  # Creates a new local int; does NOT affect caller's int
#     items.append("New")  # Mutates caller's list in place!


# my_num = 5
# my_list = ["Old"]

# modify_data(my_num, my_list)
# print("After function call -> my_num:", my_num)  # Still 5
# print("After function call -> my_list:", my_list)  # ['Old', 'New']

# print("\n--- 6. Mutable Default Argument Trap ---")


# BAD: Default list is created ONCE when function is defined, not on each call
# def add_item_buggy(item, target=[]):
#     target.append(item)
#     return target


# print("Buggy call 1:", add_item_buggy("Apple"))  # ['Apple']
# print("Buggy call 2:", add_item_buggy("Banana"))  # ['Apple', 'Banana'] (Unexpected!)

# my_string = """This is a multi-line string."""
# print(my_string)  # Output: This is a multi-line string.

# city = "Lahore"
# new_city = "B" + city[1:]
# print(new_city)  # Output: Bahore
# print(city)      # Output: Lahore (Original remains unchanged)

# language = "Python"

# print(language[-1])    # 'n' (Last character)
# print(language[-2:])   # 'on' (Last two characters)
# print(language[::-1])  # 'nohtyP' (Reverses the entire string!)

# names = ["Ali", "Ahmed", "Sara"]
# print(list(enumerate(names)))
# # Output: [(0, 'Ali'), (1, 'Ahmed'), (2, 'Sara')]

# # Example 2
# colors = ["Red", "Green"]
# print(list(enumerate(colors, start=1)))
# # Output: [(1, 'Red'), (2, 'Green')]

# # Example 3
# fruits = ["Apple", "Mango", "Banana"]
# for index, fruit in enumerate(fruits):
#     print(index, fruit)

# # Example 1
# exec("print('Hello World')")
# # Output: Hello World

# # Example 2
# exec("x = 10\nprint(x)")
# # Output: 10

# # Example 3
# exec("a = 5\nb = 10\nprint(a + b)")
# Output: 15

# word = "purple"
# languages = ("Python", "JavaScript", "Go")

# print(isinstance(word, str)) # Output: True
# print(isinstance(languages, list)) # Output: False
# print(isinstance(languages, tuple)) # Output: True

# import keyword
# print("Total Python keywords:", len(keyword.kwlist))
# print("Keywords list:", keyword.kwlist)

# a = [1, 2, 3]
# b = a
# c = [1, 2, 3]

# print("\nand / or / not:", (True and not False) or False)  # Output: True
# print("in:", 2 in a)                                      # Output: True
# print("is (same object in memory):", a is b)              # Output: True
# print("is (different objects, equal value):", a is c) 

# import asyncio

# async def fetch_message():
#   await asyncio.sleep(0.1)  # Simulates non-blocking I/O delay
#   return "Async task complete!"

# async def main_async():
#   response = await fetch_message()
#   print("\nasync / await:", response)

# asyncio.run(main_async())

# Example C: Looping over multiple sequences simultaneously with zip()
# students = ["Ali", "Sara", "Zain"]
# grades = [92, 88, 95]
# print("\nStudent grades:")
# for student, grade in zip(students, grades):
#   print(f"{student}: {grade}")

# print("\n3x3 Multiplication Table:")
# for row in range(1, 4):
#   row_output = ""
#   for col in range(1, 4):
#     row_output += f"{row * col:3d}"
#   print(row_output)

# commands = ["start", "load", "process", "quit", "ignore_me"]
# idx = 0
# print("\nProcessing commands until 'quit':")
# while idx < len(commands):
#   cmd = commands[idx]
#   idx += 1
#   if cmd == "quit":
#     print("Exiting command processor.")
#     break
#   print(f"Executing: {cmd}")

# Python pip

"""
# pip is the package installer used in Python to install code packages. A similar tool is
# Node Package Manager (npm) in JavaScript. Much like npm, pip is the same community-driven
# package space, but for Python.
#
# Packages:
# The concept of packages is not unique to pip. A package is a collection of code that is
# designed for a specific purpose. These packages are also meant to be re-used and
# distributed by other developers.
# One example is Flask. Much like how Express can facilitate the creation of server routes
# for backend development in JavaScript, Flask can offer the same reproducible and concise
# solution for developers who use Python.
#
# Python Package Index Repository (PyPI):
# The Python Package Index Repository (PyPI) hosts a large collection of packages. The
# official package installer of PyPI is pip, which is used in the command line. A good
# practice to understand how to use a package is reading its documentation on PyPI.
#
# Documentation on PyPI typically comes with the following:
# - A list of requirements to run the package.
# - Instructions for installing the package.
# - One or more examples of how the package is implemented.
#
# pip Installation:
# pip commonly comes with the installation of Python. Therefore, the first step in
# installing pip is verifying that it is already installed. This step can vary between
# versions of Python as well as what machine it is running on. The examples below are for
# version 3.6.3 and above.
"""

# import subprocess
# import sys

# # Check the active Python version
# print("Python version:", sys.version)

# # Run: py -m pip --version (or python -m pip --version on Linux/macOS)
# pip_check = subprocess.run(
#     [sys.executable, "-m", "pip", "--version"], capture_output=True, text=True
# )
# print("Pip version:", pip_check.stdout.strip())



"""
# Note: As per the pip documentation, pip maintainers no longer support Python 2 and below.
# Python 3.4 and above have pip installed by default.
#
# To upgrade pip in the terminal:
# Windows:     py -m pip install --upgrade pip
# Linux/macOS: python -m pip install --upgrade pip
#
# Installing packages from PyPI:
# In the terminal, you can install a real package (like requests or flask) instead of a
# placeholder like ACoolPackage:
# py -m pip install requests
"""


# Suitable Example: Using an installed third-party package (e.g., 'requests')
# try:
#     import requests

#     response = requests.get("https://github.com", timeout=5)
#     print("Successfully imported 'requests'! GitHub API Status:", response.status_code)
# except ImportError:
#     print(
#         "'requests' is not installed yet. Run 'pip install requests' in your terminal."
#     )


"""


# Virtual Environments with pip:
# Managing dependencies effectively is crucial when working on multiple Python projects.
# Without isolation, different projects might require different versions of the same
# package, which can lead to conflicts. Virtual environments create isolated environments
# for each project so dependencies do not interfere with one another.
#
# Step 1: Create a virtual environment (run in terminal)
# python -m venv venv_name
#
# Step 2: Activate the virtual environment (run in terminal)
# Windows:     venv_name\Scripts\activate
# Linux/macOS: source venv_name/bin/activate
#
# Step 3: Install dependencies inside the active virtual environment
# pip install -r requirements.txt
#
# Step 4: Deactivate the virtual environment when done
# deactivate

"""


# Suitable Example: Check if the script is currently running inside a virtual environment
# in_venv = sys.prefix != sys.base_prefix
# print("Running inside a virtual environment?:", in_venv)
# print("Current environment path:", sys.prefix)


# Generating a requirements.txt File:
# To help others reproduce the environment, generate a requirements.txt file listing all
# installed packages and their versions (run in terminal):
# pip freeze > requirements.txt
#
# Others can recreate the exact environment by running:
# pip install -r requirements.txt

# Suitable Example: Programmatically preview installed packages (similar to 'pip freeze')
# installed = subprocess.run(
#     [sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True
# )
# packages_list = installed.stdout.strip().splitlines()
# print(f"Total packages installed in this environment: {len(packages_list)}")
# if packages_list:
#     print("Sample installed packages:", packages_list[:5])

import random
# fruits = ["apple", "banana", "cherry", "mango"]
# print("1. choice():", random.choice(fruits))
# loot_items = ["Common Coin", "Rare Gem", "Epic Sword"]
# weights = [70, 25, 5]  # 70% chance for Coin, 25% for Gem, 5% for Sword
# print("2. choices():", random.choices(loot_items, weights=weights, k=4))
probability = random.random()
print("5. random():", round(probability, 4))

# <!-- Python notes formatting | Python lists, stacks, queues, and all list methods with code examples -->
# Python Lists
"""
# A list in Python is a sequence data type used for storing 
# a comma-separated collection of objects in a single variable.
# Lists are always ordered and can contain different types of objects 
# (strings, integers, booleans, etc.).
# Since they are mutable data types, lists are a good choice for dynamic data 
# (that may be added or removed over time).

"""

# ==============================================================================
# 1. Syntax & Creating Lists
# ==============================================================================

# With square brackets
list_a = []

# With built-in function
list_b = list()

# Lists can either be defined with square brackets ([]) or with the built-in list() constructor method.
# In any case, the values initially passed to the new list must be comma-separated.
# The following example showcases how lists can hold items of the same type or a mix of different types:

list_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
list_2 = ["one", 2, "3"]

# Creating lists from other iterables using list():
chars_from_string = list("Python")       # ['P', 'y', 't', 'h', 'o', 'n']
nums_from_range = list(range(1, 6))      # [1, 2, 3, 4, 5]
from_tuple = list((10, 20, 30))          # [10, 20, 30]


# ==============================================================================
# 2. Indexing, Slicing, and Updating Lists
# ==============================================================================
colors = ["red", "green", "blue", "yellow", "purple"]

# Positive and negative indexing
print("First item:", colors[0])          # Output: red
print("Last item:", colors[-1])          # Output: purple

# Slicing [start:stop:step]
print("Slice [1:4]:", colors[1:4])       # Output: ['green', 'blue', 'yellow']
print("Every 2nd item:", colors[::2])    # Output: ['red', 'blue', 'purple']

# Modifying elements (Lists are mutable)
colors[1] = "emerald"
print("Modified list:", colors)          # Output: ['red', 'emerald', 'blue', 'yellow', 'purple']


# ==============================================================================
# 3. Stacks and Queues
# ==============================================================================

# A. Stacks (LIFO - Last-In, First-Out)
# Stacks follow a “last-in, first-out” insertion order.
# This behavior can be showcased with the .append() and .pop() methods for adding to and removing from the top of the stack:

stack_example = ["a", "b", "c"]
print("\nInitial stack:", stack_example)
# Output: ['a', 'b', 'c']

stack_example.append(1)
stack_example.append(2)
stack_example.append(3)
print("Stack after pushes:", stack_example)
# Output: ['a', 'b', 'c', 1, 2, 3]

stack_example.pop()
stack_example.pop()
print("Stack after pops:", stack_example)
# Output: ['a', 'b', 'c', 1]


# B. Queues (FIFO - First-In, First-Out)
# Queues follow a “first-in, first-out” insertion order and also utilize the .append() and .pop() methods:

queue_example = ["a", "b", "c"]
print("\nInitial queue:", queue_example)
# Output: ['a', 'b', 'c']

queue_example.append(1)
queue_example.append(2)
print("Queue after enqueues:", queue_example)
# Output: ['a', 'b', 'c', 1, 2]

queue_example.pop(0)
print("Queue after dequeue:", queue_example)
# Output: ['b', 'c', 1, 2]

# While using a list as a queue is possible, it is not efficient because applying .pop(0) to the first item
# requires shifting all remaining items by one spot and reassigning indices (O(n) time).
# Instead, a deque object from the collections module should be used to efficiently add/remove from a queue (O(1) time):

from collections import deque

efficient_queue = deque(["a", "b", "c"])
efficient_queue.append(1)
efficient_queue.append(2)
removed_first = efficient_queue.popleft()  # Fast O(1) removal from the left
print("Efficient deque after popleft:", list(efficient_queue), "| Removed:", removed_first)


# ==============================================================================
# 4. All Built-in List Methods with Examples
# ==============================================================================

# 1. .append(item)
# Adds a single item to the end of a list in Python.
fruits = ["apple", "banana"]
fruits.append("cherry")
print("\n1. append():", fruits)  # Output: ['apple', 'banana', 'cherry']


# 2. .extend(iterable)
# Adds the elements of an iterable (like a list, tuple, or string) to the end of the current list.
fruits.extend(["mango", "grape"])
print("2. extend():", fruits)    # Output: ['apple', 'banana', 'cherry', 'mango', 'grape']


# 3. .insert(index, item)
# Adds an element to a specific index in a list (shifts existing elements to the right).
fruits.insert(1, "orange")
print("3. insert():", fruits)    # Output: ['apple', 'orange', 'banana', 'cherry', 'mango', 'grape']


# 4. .remove(value)
# Removes the first occurrence of an item from a list by passing in its value.
# (Raises ValueError if the item is not found).
fruits.remove("banana")
print("4. remove():", fruits)    # Output: ['apple', 'orange', 'cherry', 'mango', 'grape']


# 5. .pop([index])
# Removes an element at the specified position from a list and returns it.
# If no index is specified, removes and returns the last item.
last_fruit = fruits.pop()
second_fruit = fruits.pop(1)
print("5. pop():", fruits, "| Popped:", last_fruit, "and", second_fruit)


# 6. .index(value, [start, end])
# Returns the index of the first occurrence of a specified element in a list.
numbers = [10, 20, 30, 20, 40, 20]
first_20_idx = numbers.index(20)
next_20_idx = numbers.index(20, 2)  # Search starting from index 2
print("6. index(): First 20 at", first_20_idx, "| Next 20 at", next_20_idx)  # Output: 1 and 3


# 7. .count(value)
# Returns the number of occurrences of a specified element in a list.
count_of_20 = numbers.count(20)
print("7. count(): 20 appears", count_of_20, "times")  # Output: 3


# 8. .sort(key=None, reverse=False)
# Sorts the elements of a list IN PLACE in ascending or descending order.
scores = [88, 95, 72, 100, 84]
scores.sort()
print("8a. sort() ascending:", scores)    # Output: [72, 84, 88, 95, 100]

scores.sort(reverse=True)
print("8b. sort() descending:", scores)   # Output: [100, 95, 88, 84, 72]

# Custom sorting using 'key':
words = ["banana", "pie", "apple", "kiwi"]
words.sort(key=len)
print("8c. sort() by length:", words)     # Output: ['pie', 'kiwi', 'apple', 'banana']


# 9. .reverse()
# Reverses the elements in the list IN PLACE.
letters = ["x", "y", "z"]
letters.reverse()
print("9. reverse():", letters)  # Output: ['z', 'y', 'x']


# 10. .copy()
# Returns a shallow copy of a list (modifying the copy does not affect the original top-level list).
original = [1, 2, 3]
cloned = original.copy()
cloned.append(4)
print("10. copy(): Original =", original, "| Cloned =", cloned)


# 11. .clear()
# Removes all items from the list, leaving it empty [].
cloned.clear()
print("11. clear(): Cloned after clear =", cloned)  # Output: []


# ==============================================================================
# 5. More Possible Operations & Patterns with Lists
# ==============================================================================

# Concatenation (+) and Repetition (*)
combined = [1, 2] + [3, 4]        # [1, 2, 3, 4]
repeated = ["Hi"] * 3             # ['Hi', 'Hi', 'Hi']

# Membership testing (in / not in)
print("\nIs 'apple' in fruits?:", "apple" in fruits)

# Unpacking list elements
coordinates = [10, 20, 30]
x, y, z = coordinates
first, *rest = [100, 200, 300, 400]
print("Unpacked:", x, y, z, "| First & Rest:", first, rest)

# Nested Lists (2D Matrix)
grid = [[1,2,3],[4,5,6],[7, 8, 9]]
print("Center element of 3x3 grid:", grid[1][1])  # Output: 5
