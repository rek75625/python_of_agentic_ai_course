# Python Errors => The two types of errors in Python are syntax errors and exceptions.

# <!-- Python notes formatting | Python syntax errors, exceptions, custom exceptions with examples -->
# Syntax Errors
# Syntax errors (also known as parsing errors) occur when a sequence of characters, or tokens, violates the syntax of the Python programming language:

# File "script.py", line 1
#   while True print("Hello world!")
#                    ^
# SyntaxError: invalid syntax

# The parser repeats the offending line and displays a little arrow ^ pointing at the earliest point in the line where the error was detected.
# The error is caused by (or at least detected at) the token preceding the arrow in the example, the error is detected at the print() function, since a colon : is missing before it.
# File name and line number are printed to state where the error originated.

# Example of SyntaxError (commented out so the script can run):
# while True print("Hello world!")  # Missing colon ':' after True


# Exceptions
# Even if a statement or expression is syntactically correct, it may cause an error when an attempt is made to execute it.
# Errors detected during execution are called exceptions and are not unconditionally fatal.
# Most exceptions are not handled by programs, however, and result in error messages as shown here:


# 1. ValueError
# ValueError is thrown when a function’s argument is of the correct type, but an inappropriate value, such as being out of range.

# Traceback (most recent call last):
#   File "script.py", line 1, in <module>
#     int('xyz')
# ValueError: invalid literal for int() with base 10: 'xyz'

try:
  num = int('xyz')
except ValueError as e:
  print(f"Caught ValueError: {e}")


# 2. NameError
# NameError is thrown when an object could not be found.

# Traceback (most recent call last):
#   File "script.py", line 1, in <module>
#     age
# NameError: name 'age' is not defined

try:
  print(undeclared_variable)
except NameError as e:
  print(f"Caught NameError: {e}")


# 3. IndexError
# IndexError is thrown when trying to access an item at an invalid index.

# Traceback (most recent call last):
#   File "script.py", line 1, in <module>
#     employees[3]
# IndexError: list index out of range

employees = ["Alice", "Bob", "Charlie"]
try:
  print(employees[3])
except IndexError as e:
  print(f"Caught IndexError: {e}")


# 4. ModuleNotFoundError
# ModuleNotFoundError is thrown when a module could not be found.

# Traceback (most recent call last):
#   File "script.py", line 1, in <module>
#     import notamodule
# ModuleNotFoundError: No module named 'notamodule'

try:
  import notamodule
except ModuleNotFoundError as e:
  print(f"Caught ModuleNotFoundError: {e}")


# 5. TypeError
# TypeError is thrown when a function’s argument is of an inappropriate type.

# Traceback (most recent call last):
#   File "script.py", line 1, in <module>
#     max(True)
# TypeError: 'bool' object is not iterable

try:
  result = "age: " + 25
except TypeError as e:
  print(f"Caught TypeError: {e}")


# 6. ZeroDivisionError
# ZeroDivisionError is thrown when the second operator in the division is zero.

# Traceback (most recent call last):
#   File "script.py", line 1, in <module>
#     ratio = 100 / 0
# ZeroDivisionError: division by zero

try:
  ratio = 100 / 0
except ZeroDivisionError as e:
  print(f"Caught ZeroDivisionError: {e}")


# More Common Built-in Python Errors & Exceptions

# 7. KeyError
# Raised when trying to access a dictionary key that does not exist.
user = {"name": "Sara", "role": "Admin"}
try:
  print(user["email"])
except KeyError as e:
  print(f"Caught KeyError: {e}")


# 8. AttributeError
# Raised when an invalid attribute reference or assignment is made on an object.
text = "hello"
try:
  text.append("world")  # Strings do not have an .append() method
except AttributeError as e:
  print(f"Caught AttributeError: {e}")


# 9. FileNotFoundError
# Raised when trying to open or access a file or directory that does not exist.
try:
  with open("missing_file.txt", "r") as file:
    content = file.read()
except FileNotFoundError as e:
  print(f"Caught FileNotFoundError: {e}")


# 10. IndentationError (Subclass of SyntaxError)
# Raised when code blocks are not indented properly.
# Example (commented out so the script runs):
# def greet():
# print("Hello")  # IndentationError: expected an indented block


# 11. ImportError
# Raised when an import statement has trouble loading a module or a specific item from a module.
try:
  from math import non_existent_function
except ImportError as e:
  print(f"Caught ImportError: {e}")


# 12. StopIteration
# Raised by built-in next() and an iterator's __next__() method when there are no further items.
numbers = iter([1, 2])
try:
  print(next(numbers))  # 1
  print(next(numbers))  # 2
  print(next(numbers))  # Raises StopIteration
except StopIteration:
  print("Caught StopIteration: No more items in iterator")


# 13. OverflowError
# Raised when the result of an arithmetic operation is too large to be represented.
import math
try:
  print(math.exp(1000))
except OverflowError as e:
  print(f"Caught OverflowError: {e}")


# 14. RecursionError
# Raised when the maximum recursion depth (call stack limit) is exceeded.
def infinite_recursion():
  return infinite_recursion()

try:
  infinite_recursion()
except RecursionError as e:
  print(f"Caught RecursionError: {e}")


# 15. AssertionError
# Raised when an assert statement fails.
try:
  score = -10
  assert score >= 0, "Score cannot be negative"
except AssertionError as e:
  print(f"Caught AssertionError: {e}")


# 16. MemoryError
# Raised when an operation runs out of memory.
# Example (commented out to prevent crashing):
# huge_list = [1] * (10**12)


# 17. KeyboardInterrupt
# Raised when the user hits the interrupt key (usually Ctrl+C or Delete) during execution.
# try:
#   while True:
#     pass
# except KeyboardInterrupt:
#   print("Program interrupted by user")


# Custom Exceptions
# Custom exceptions can be used to define and handle application-specific errors.
# This can be done by creating a sub-class of the built-in Exception class.
# Custom exceptions help provide clear feedback to users about unexpected behavior, aid in debugging, and can be used throughout the program.

# Defining Custom Exceptions
# To define a custom exception, a new class can be created by inheriting Exception and the constructor can be optionally overridden to provide additional information:

# Custom exception for invalid age input
class InvalidAgeError(Exception):
  def __init__(self, message, age=None):
    super().__init__(message)
    self.age = age

# Using Custom Exceptions
# Once a custom exception has been created, it can raise custom error messages for invalid inputs.
# For example, the following function raises an error if the user inputs an age not between 0 and 130:

def validate_age(age):
  if not isinstance(age, int):
    raise InvalidAgeError("Age must be an integer.", age)
  if age < 0 or age > 130:
    raise InvalidAgeError(f"{age} is not a valid age. Please choose an age between 0 and 130.", age)

# Example
# Once the custom exception is defined, it can be used to handle errors in a try-except block.
# The following example demonstrates how to raise the custom exception when an invalid age is provided:

try:
  validate_age(-5)
except InvalidAgeError as e:
  print(f"Error: {e}")

# Here is the output:
# Error: -5 is not a valid age. Please choose an age between 0 and 130.


# More Examples of Custom Exceptions & Exception Handling

# Example A: Banking Withdrawal with Custom Exception & Extra Attributes
class InsufficientFundsError(Exception):
  def __init__(self, balance, amount):
    self.balance = balance
    self.amount = amount
    super().__init__(f"Cannot withdraw ${amount}. Available balance is only ${balance}.")

def withdraw(balance, amount):
  if amount > balance:
    raise InsufficientFundsError(balance, amount)
  return balance - amount

try:
  withdraw(100, 250)
except InsufficientFundsError as e:
  print(f"Transaction failed: {e} (Short by: ${e.amount - e.balance})")


# Example B: Full try-except-else-finally Block
# - try: Code that might raise an exception
# - except: Runs if an exception occurs
# - else: Runs ONLY if no exception occurred in try
# - finally: Always runs (used for cleanup)

def divide_numbers(a, b):
  try:
    result = a / b
  except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
  except TypeError:
    print("Error: Both inputs must be numbers.")
  else:
    print(f"Division successful! Result: {result}")
  finally:
    print("Execution of divide_numbers completed.")

divide_numbers(10, 2)
divide_numbers(10, 0)
