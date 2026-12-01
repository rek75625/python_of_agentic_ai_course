# <!-- Python notes formatting | Python first-class and higher-order functions with examples -->
# First-Class Functions & Higher-Order Functions in Python

# ==============================================================================
# PART 1: First-Class Functions (Functions as First-Class Objects)
# ==============================================================================
# In Python, functions are treated as "first-class citizens" (first-class objects).
# This means a function can be used just like any other data type (such as int, str, or list).
# Specifically, a first-class function can be:
# 1. Assigned to a variable.
# 2. Stored inside data structures (lists, tuples, dictionaries).
# 3. Passed as an argument to another function.
# 4. Returned as a value from another function.


# Example 1: Assigning a Function to a Variable
# You can assign a function to a variable without parentheses () and call it via the new name.
def greet(name):
  return f"Hello, {name}!"

say_hello = greet  # No parentheses: assigns the function object itself
print(say_hello("Ali"))   # Output: Hello, Ali!
print(greet("Sara"))      # Output: Hello, Sara!


# Example 2: Storing Functions in Data Structures (Lists & Dictionaries)
# Functions can be placed inside lists or dictionaries for dynamic selection (dispatch tables).
def add(a, b):
  return a + b

def subtract(a, b):
  return a - b

def multiply(a, b):
  return a * b

# Storing in a list
func_list = [add, subtract, multiply]
for func in func_list:
  print(func(10, 5))  # Outputs: 15, 5, 50

# Storing in a dictionary (Command / Dispatch pattern)
operations = {
  "add": add,
  "sub": subtract,
  "mul": multiply
}
chosen_op = "mul"
print(operations[chosen_op](6, 7))  # Output: 42


# Example 3: Passing a Function as an Argument
def shout(text):
  return text.upper() + "!"

def whisper(text):
  return text.lower() + "..."

def speak(style_func, message):
  print(style_func(message))

speak(shout, "Python is awesome")    # Output: PYTHON IS AWESOME!
speak(whisper, "Python is awesome")  # Output: python is awesome...


# Example 4: Returning a Function from Another Function (Closures)
def create_power_function(exponent):
  def power(base):
    return base ** exponent
  return power  # Returns the inner function object

square = create_power_function(2)
cube = create_power_function(3)

print(square(4))  # Output: 16
print(cube(4))    # Output: 64


# ==============================================================================
# PART 2: Higher-Order Functions (HOFs)
# ==============================================================================
# A Higher-Order Function is a function that does AT LEAST ONE of the following:
# 1. Takes one or more functions as arguments (parameters).
# 2. Returns a function as its result.
# Note: Higher-order functions are possible because Python supports first-class functions.


# ------------------------------------------------------------------------------
# A. Built-in Higher-Order Functions in Python
# ------------------------------------------------------------------------------

# 1. map(function, iterable)
# Applies a function to every item in an iterable and returns a map object (iterator).
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print("map() result:", doubled)  # Output: [2, 4, 6, 8, 10]


# 2. filter(function, iterable)
# Filters elements from an iterable for which the predicate function returns True.
ages = [12, 18, 25, 14, 30, 17]
adults = list(filter(lambda age: age >= 18, ages))
print("filter() result:", adults)  # Output: [18, 25, 30]


# 3. functools.reduce(function, iterable)
# Applies a function of two arguments cumulatively to items in an iterable to reduce it to one value.
from functools import reduce

values = [1, 2, 3, 4, 5]
total_sum = reduce(lambda acc, curr: acc + curr, values)
print("reduce() result:", total_sum)  # Output: 15


# 4. sorted(iterable, key=function)
# Takes a 'key' function that transforms each element before comparison.
words = ["banana", "pie", "Washington", "book"]
sorted_by_length = sorted(words, key=len)
print("sorted() by length:", sorted_by_length)  # Output: ['pie', 'book', 'banana', 'Washington']

students = [("Zain", 85), ("Ayesha", 92), ("Omar", 78)]
sorted_by_grade = sorted(students, key=lambda student: student[1], reverse=True)
print("sorted() by grade:", sorted_by_grade)  # Output: [('Ayesha', 92), ('Zain', 85), ('Omar', 78)]


# 5. min() and max() with key=function
# Finds the minimum or maximum item based on a custom key function.
longest_word = max(words, key=len)
print("max() by length:", longest_word)  # Output: Washington


# ------------------------------------------------------------------------------
# B. Custom Higher-Order Functions (More Practical Examples)
# ------------------------------------------------------------------------------

# Example 1: Custom Pipeline / Processor (Takes multiple functions)
def clean_whitespace(text):
  return text.strip()

def to_title_case(text):
  return text.title()

def add_period(text):
  return text if text.endswith(".") else text + "."

def process_text(text, steps):
  for step_func in steps:
    text = step_func(text)
  return text

raw_text = "   welcome to python programming   "
formatted = process_text(raw_text, [clean_whitespace, to_title_case, add_period])
print("Pipeline result:", formatted)  # Output: Welcome To Python Programming.


# Example 2: Custom Filter / Validator Factory (Returns a function)
def make_range_checker(min_val, max_val):
  def is_valid(number):
    return min_val <= number <= max_val
  return is_valid

is_valid_percentage = make_range_checker(0, 100)
is_valid_temperature = make_range_checker(-50, 60)

print(is_valid_percentage(85))    # Output: True
print(is_valid_percentage(120))   # Output: False
print(is_valid_temperature(25))   # Output: True


# Example 3: Function Decorator (Both takes a function AND returns a new function)
def execution_timer(func):
  import time
  def wrapper(*args, **kwargs):
    start = time.time()
    result = func(*args, **kwargs)
    end = time.time()
    print(f"'{func.__name__}' ran in {end - start:.6f} seconds")
    return result
  return wrapper

@execution_timer
def compute_squares(n):
  return [i ** 2 for i in range(n)]

compute_squares(1000)


# Summary Comparison:
# - First-Class Functions: A language property (functions are values/objects that can be stored, passed, and returned).
# - Higher-Order Functions: A function design pattern that accepts functions as arguments or returns a function.
