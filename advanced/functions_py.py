# Python Functions
"""
A function in Python is a block of code that allows tasks to be performed multiple times within 
a program without having to be rewritten. It helps in reducing code duplication, 
improving readability and organization, dividing a program into smaller chunks, 
and facilitate debugging and testing.
"""
# <!-- Python notes formatting | Python functions, return, yield, built-in functions, higher-order functions with examples -->
# Defining a Function
# Python functions are defined with the def keyword followed by the name of the function and parentheses:

# Define a function
def hello():
  print("Hello, world!")

# Call the function
hello()

# In this example, the hello() function prints the given message to the console.
# Here is the output:
# Hello, world!


# Defining a Function with Parameters
# Python functions can be defined with parameters, which help in passing data to the function:

# Define a function
def hello_person(name):
  print(f"Hello, {name}!")

# Call the function
hello_person("Robin")

# In this example, a name is passed to the function as an argument, which is stored in the name parameter (variable).
# Here is the output:
# Hello, Robin!
# Note: Function names in Python are written in snake_case.


# Returning Values from a Function
# In Python, a value can be returned from a function in two ways:
# 1. Using the return keyword
# 2. Using the yield keyword

# Returning Values Using return
# The return keyword is used to return a value from a Python function.
# The value returned can then be stored in a variable and used in the program.
# In this example, the check_leap_year() function returns a string that indicates if the given year is a leap year or not:

# Define a function
def check_leap_year(year):
  if year % 4 == 0:
    return str(year) + " is a leap year."
  else:
    return str(year) + " is not a leap year."

# Store the year to check in a variable
year_to_check = 2018

# Call the function
returned_value = check_leap_year(year_to_check)

print(returned_value)

# The resulting output will look like this:
# 2018 is not a leap year.


# Returning Values Using yield
# A function can also return values with the yield keyword.
# Like return, yield suspends the function’s execution and returns the value specified.
# Unlike return, the yield statement retains the state of the function and will resume where it left off on the next function call (i.e., execution resumes after the last yield statement).
# This way, the function can produce a number of values over time.
# Functions using yield rather than return are known as generator functions. Such a function can be used as an iterator.
# This example will automatically generate successive Fibonacci numbers:

# Function to produce infinite Fibonacci numbers
def fibonacci():
  # Generate first number
  a = 1
  yield a

  # Generate second number
  b = 1
  yield b

  # Infinite loop
  while True:
    # Return sum of a + b
    c = a + b
    yield c

    # Function resumes loop here on next call
    a = b
    b = c

# Iterate through the Fibonacci sequence until a limit is reached
for num in fibonacci():
  if num > 50:
    break

  print(num)

# Here is the output:
# 1
# 1
# 2
# 3
# 5
# 8
# 13
# 21
# 34


# Python Library Functions (Built-in Functions)
# Python library functions are built-in functions that are always available for use without needing to define them explicitly.
# These functions are a part of the Python standard library and help perform common tasks like mathematical operations, type conversions, string manipulations, and more.

# Example: Using the len() Function
# The len() function returns the total number of elements in an object like a string, list, tuple, etc.
my_list = [10, 20, 30, 40]
print(len(my_list))  # Output: 4

# More Built-in Library Functions with Examples:
nums = [-15, 4, 22, 9, 0]

# print() - Outputs text or variables to the console
print("Numbers:", nums)

# max() - Returns the largest item in an iterable
print("Max:", max(nums))  # Output: 22

# min() - Returns the smallest item in an iterable
print("Min:", min(nums))  # Output: -15

# sum() - Sums all numeric items in an iterable
print("Sum:", sum(nums))  # Output: 20

# abs() - Returns the absolute (non-negative) value of a number
print("Abs of -15:", abs(-15))  # Output: 15

# round() - Rounds a floating-point number to a given number of decimals
print("Rounded:", round(3.14159, 2))  # Output: 3.14

# type() - Returns the data type of an object
print("Type:", type(nums))  # Output: <class 'list'>

# sorted() - Returns a new sorted list from an iterable
print("Sorted:", sorted(nums))  # Output: [-15, 0, 4, 9, 22]

# enumerate() - Adds a counter to an iterable and returns index-value pairs
for index, value in enumerate(["a", "b", "c"]):
  print(f"Index {index}: {value}")

# zip() - Combines multiple iterables element-by-element into tuples
names = ["Ali", "Sara"]
scores = [95, 88]
print("Zipped:", list(zip(names, scores)))  # Output: [('Ali', 95), ('Sara', 88)]

# any() & all() - Checks if any or all elements in an iterable are True
flags = [True, False, True]
print("Any True:", any(flags))  # Output: True
print("All True:", all(flags))  # Output: False


# Higher-Order Functions
# In Python, functions are treated as first-class objects.
# This means that they can be assigned to variables, stored in data structures, and passed to or returned from other functions.
# Functions are considered to be higher-order values because they can be used as parameters or return values for other functions.

# Example 1: Using the filter() Function
# The built-in filter() function filters elements from an iterable that satisfy a specific condition.
# filter() takes a predicate (a function that returns a boolean value) and an iterable, and returns a new iterable containing all elements that make the predicate True.

def is_perfect_square(n):
  return (n ** 0.5).is_integer()

numbers = [3, 4, 37, 9, 7, 32, 25, 81, 79, 100]
perfect_squares = filter(is_perfect_square, numbers)
print(list(perfect_squares))  # Output: [4, 9, 25, 81, 100]


# Example 2: Using the map() Function
# Applies a given function to every item in an iterable and returns an iterator of results.
def square(x):
  return x * x

squared_numbers = map(square, [1, 2, 3, 4, 5])
print(list(squared_numbers))  # Output: [1, 4, 9, 16, 25]


# Example 3: Using functools.reduce()
# Applies a rolling computation to sequential pairs of values in an iterable to reduce it to a single value.
from functools import reduce

def multiply(a, b):
  return a * b

product = reduce(multiply, [1, 2, 3, 4])
print("Product:", product)  # Output: 24


# Example 4: Custom Higher-Order Function (Accepting & Returning Functions)
def apply_operation(func, value):
  return func(value)

def make_multiplier(factor):
  def multiplier(number):
    return number * factor
  return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)
print(apply_operation(double, 10))  # Output: 20
print(apply_operation(triple, 10))  # Output: 30


# More Possible Function Types & Parameter Patterns in Python

# 1. Default Parameters & Keyword Arguments
def create_profile(username, role="User", active=True):
  return f"{username} | Role: {role} | Active: {active}"

print(create_profile("zain"))                         # Uses defaults
print(create_profile("sara", role="Admin"))           # Keyword argument


# 2. Variable-Length Arguments (*args and **kwargs)
# *args collects extra positional arguments into a tuple.
# **kwargs collects extra keyword arguments into a dictionary.
def order_summary(customer, *items, **details):
  print(f"Customer: {customer}")
  print(f"Items: {items}")
  print(f"Details: {details}")

order_summary("Ayesha", "Coffee", "Muffin", table=5, takeout=False)


# 3. Lambda (Anonymous) Functions
# Small one-line functions defined with the lambda keyword.
add = lambda x, y: x + y
print("Lambda add:", add(5, 7))  # Output: 12


# 4. Returning Multiple Values (Packed as a Tuple)
def min_max(values):
  return min(values), max(values)

lowest, highest = min_max([12, 45, 7, 89, 23])
print(f"Lowest: {lowest}, Highest: {highest}")  # Output: Lowest: 7, Highest: 89


# 5. Recursive Functions (A function calling itself)
def factorial(n):
  if n == 0 or n == 1:
    return 1
  return n * factorial(n - 1)

print("Factorial of 5:", factorial(5))  # Output: 120


# 6. Decorator Functions (Wrapping a function to extend its behavior)
def logger_decorator(func):
  def wrapper(*args, **kwargs):
    print(f"Calling function: {func.__name__}")
    return func(*args, **kwargs)
  return wrapper

@logger_decorator
def say_hi(person):
  print(f"Hi, {person}!")

say_hi("Omar")
