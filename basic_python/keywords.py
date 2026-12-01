# Python Keywords
"""
# Certain keywords are reserved in Python and are not available to be 
# assigned as variables or named functions.
# There are many keywords where some specialize in control-flow (e.g. if/else and for) 
# while others work as operators (e.g. and, in, and is).
"""

# Viewing all built-in Python keywords programmatically:
import keyword
print("Total Python keywords:", len(keyword.kwlist))
print("Keywords list:", keyword.kwlist)


# ==============================================================================
# 1. Value & Boolean Keywords: True, False, None
# ==============================================================================
is_ready = True
has_errors = False
result = None

print("\nValues:", is_ready, has_errors, result)


# ==============================================================================
# 2. Logical, Membership & Identity Operator Keywords: and, or, not, in, is
# ==============================================================================
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print("\nand / or / not:", (True and not False) or False)  # Output: True
print("in:", 2 in a)                                      # Output: True
print("is (same object in memory):", a is b)              # Output: True
print("is (different objects, equal value):", a is c)     # Output: False


# ==============================================================================
# 3. Conditional Control-Flow Keywords: if, elif, else
# ==============================================================================
score = 85
if score >= 90:
  grade = "A"
elif score >= 80:
  grade = "B"
else:
  grade = "C"
print("\nGrade:", grade)  # Output: B


# ==============================================================================
# 4. Loop & Loop-Control Keywords: for, while, break, continue, pass
# ==============================================================================

# for, continue, break
# continue: Skips the rest of the current loop iteration and moves to the next one immediately.
# break: Immediately exits the nearest enclosing for or while loop.
print("\nLoop with continue and break:")
for num in range(1, 10):
  if num % 2 == 0:
    continue  # Skip even numbers
  if num == 7:
    break     # Stop loop completely at 7
  print(num)  # Outputs: 1, 3, 5

# while & pass
# pass: Acts as a placeholder in Python code, allowing empty code blocks to run without causing errors.
count = 0
while count < 3:
  count += 1
  if count == 2:
    pass  # Placeholder: do nothing on count 2
print("Final while count:", count)  # Output: 3


# ==============================================================================
# 5. Function & Generator Keywords: def, return, yield, lambda
# ==============================================================================

# def & return
# def: Allows users to define a function.
# return: Ends a function and sends a value back to the caller.
def add_numbers(x, y):
  return x + y

print("\ndef & return:", add_numbers(4, 6))  # Output: 10

# yield
# yield: Turns a function into a generator, producing values one at a time while retaining state between calls.
def count_up_to(limit):
  n = 1
  while n <= limit:
    yield n
    n += 1

print("yield generator:", list(count_up_to(4)))  # Output: [1, 2, 3, 4]

# lambda
# lambda: Produces an anonymous function expression.
square = lambda x: x ** 2
print("lambda:", square(5))  # Output: 25


# ==============================================================================
# 6. Class & Namespace Deletion Keywords: class, del
# ==============================================================================

# class: Used for defining classes in Python.
class Car:
  def __init__(self, brand):
    self.brand = brand

my_car = Car("Toyota")
print("\nclass instance:", my_car.brand)

# del: Removes an object, variable, list item, or dictionary key from the namespace.
temp_var = "Delete me"
del temp_var

items = ["apple", "banana", "cherry"]
del items[1]
print("List after del:", items)  # Output: ['apple', 'cherry']


# ==============================================================================
# 7. Exception Handling & Debugging Keywords: try, except, finally, raise, assert
# ==============================================================================

# assert: Confirms the truthiness of a given statement (raises AssertionError if False).
age = 20
assert age >= 18, "Must be at least 18"

# try, except, raise, finally
# try: Attempts to execute a block of code and lets the program handle exceptions gracefully if errors occur.
# except: Catches and handles exceptions raised in the try block.
# raise: Manually triggers an exception.
# finally: Defines a block of code that always runs after a try block, regardless of whether an exception was raised.
try:
  value = -5
  if value < 0:
    raise ValueError("Negative value not allowed")
except ValueError as err:
  print("\nCaught exception:", err)
finally:
  print("finally block always executes")


# ==============================================================================
# 8. Module Import Keywords: import, from, as
# ==============================================================================
# import: Imports an entire module.
# from: Used to import specific attributes, classes, or functions from a Python module.
# as: Creates an alias for an imported module/item or an exception/context manager target.
from math import sqrt as square_root
print("\nfrom ... import ... as:", square_root(16))  # Output: 4.0


# ==============================================================================
# 9. Scope Keywords: global, nonlocal
# ==============================================================================

# global: Creates or references a global variable that can be updated inside a function.
counter = 0

def increment_global():
  global counter
  counter += 1

increment_global()
print("\nglobal counter:", counter)  # Output: 1

# nonlocal: Declares a variable inside a nested function that refers to a variable in the nearest enclosing scope (not global).
def outer():
  message = "Initial"
  def inner():
    nonlocal message
    message = "Updated by inner"
  inner()
  return message

print("nonlocal message:", outer())  # Output: Updated by inner


# ==============================================================================
# 10. Context Manager Keyword: with
# ==============================================================================
# with: Simplifies resource management by automatically handling setup and teardown actions using context managers.
import os

with open("keyword_demo.txt", "w") as f:
  f.write("Managed safely with 'with'")

with open("keyword_demo.txt", "r") as f:
  print("\nwith statement read:", f.read())

if os.path.exists("keyword_demo.txt"):
  os.remove("keyword_demo.txt")


# ==============================================================================
# 11. Asynchronous Programming Keywords: async, await
# ==============================================================================
# async: Allows users to define an asynchronous function (coroutine) in Python.
# await: Pauses the execution of an asynchronous function until the awaited coroutine, task, or awaitable object finishes.
import asyncio

async def fetch_message():
  await asyncio.sleep(0.1)  # Simulates non-blocking I/O delay
  return "Async task complete!"

async def main_async():
  response = await fetch_message()
  print("\nasync / await:", response)

asyncio.run(main_async())


# ==============================================================================
# 12. Structural Pattern Matching (Soft Keywords in Python 3.10+): match, case
# ==============================================================================
http_code = 404
match http_code:
  case 200:
    print("\nStatus: OK")
  case 404:
    print("\nStatus: Not Found")
  case _:
    print("\nStatus: Other")
