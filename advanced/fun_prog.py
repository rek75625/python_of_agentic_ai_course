# <!-- Python notes formatting | Functional programming principles with Python code examples -->
# Functional Programming
# Functional programming (FP) is a declarative software development paradigm that encourages constructing programs
# by composing pure functions and evaluating expressions instead of statements.
# The functions are isolated and independent of the state of the application.
#
# In FP, dependencies such as variables or objects needed for a function are always declared explicitly by passing
# them into the function as arguments. Any operation inside the function is therefore bound to the arguments passed,
# instead of depending on global objects or variables. This makes the function:
# - Suitable for testing and debugging.
# - Predictable, reusable, and stable when refactoring code.
# FP helps make code more modular and understandable.


# Core Principles of FP
# FP revolves around a few fundamental concepts that are important to discern in order to understand
# what makes it a popular approach to software development.


# ==============================================================================
# 1. First-Class Entities (and Higher-Order Functions)
# ==============================================================================
# In FP, functions are considered to be first-class entities. This means that functions can be:
# - Assigned to a variable.
# - Passed as arguments into other functions.
# - Returned from other functions, just as any other data type can.
# Higher-order functions are a type of first-class functions, as they can take functions as arguments and/or return a function.

def apply_discount(price):
  return price * 0.90

# Assigned to a variable
discount_fn = apply_discount

# Passed as an argument to a higher-order function
def calculate_final_price(price, pricing_strategy):
  return pricing_strategy(price)

# Returned from another function
def make_tax_calculator(tax_rate):
  def add_tax(amount):
    return amount * (1 + tax_rate)
  return add_tax

sales_tax = make_tax_calculator(0.08)
discounted = calculate_final_price(100, discount_fn)
print("Final price with discount & tax:", round(sales_tax(discounted), 2))  # Output: 97.2


# ==============================================================================
# 2. Pure Functions (and Referential Transparency)
# ==============================================================================
# Pure functions are the bread and butter of FP. They are functions that always produce the same output
# for the same set of inputs and do not cause any side effects.
# The application state is not impacted apart from the return value of the pure functions and no data is altered.
# This aspect is known as referential transparency: pure functions can be replaced with their returned value
# without changing the behavior of a program.

# Impure Function Example (Depends on and mutates external state - AVOID in FP):
total_score = 0
def add_points_impure(points):
  global total_score
  total_score += points  # Side effect: modifies external variable
  return total_score

# Pure Function Example (Explicit inputs, no side effects, deterministic output):
def add_points_pure(current_score, points):
  return current_score + points

print("Pure call 1:", add_points_pure(10, 5))  # Always returns 15
print("Pure call 2:", add_points_pure(10, 5))  # Always returns 15 (referentially transparent)


# ==============================================================================
# 3. Immutability
# ==============================================================================
# That latter property of pure functions can further be defined as immutability.
# This means that variables or objects outside of the function are unaffected.
# Instead, copies are created and returned from the function if needed.
# Generally speaking, FP is about avoiding a shared mutable state, which is when different parts of the program
# are able to access data that can be modified and that exist in a shared scope.

# Impure / Mutable approach (mutates the original list in place):
def append_item_mutating(items, new_item):
  items.append(new_item)
  return items

# Functional / Immutable approach (creates and returns a new copy without changing the original):
def append_item_immutable(items, new_item):
  return [*items, new_item]  # Or tuple(items) + (new_item,) for strictly immutable tuples

original_cart = ("apple", "banana")
updated_cart = append_item_immutable(original_cart, "orange")

print("Original cart (unchanged):", original_cart)  # Output: ('apple', 'banana')
print("Updated cart (new copy):", updated_cart)     # Output: ['apple', 'banana', 'orange']


# ==============================================================================
# 4. Function Composition
# ==============================================================================
# The process of composing functions can be described by chaining two or more function calls;
# once the first function is called, its return value is passed to a second function as an argument.

def remove_spaces(text):
  return text.strip()

def to_lowercase(text):
  return text.lower()

def replace_spaces_with_dashes(text):
  return text.replace(" ", "-")

# Direct nested composition:
raw_title = "   Functional Programming in Python   "
slug = replace_spaces_with_dashes(to_lowercase(remove_spaces(raw_title)))
print("Composed slug (nested):", slug)  # Output: functional-programming-in-python

# Reusable compose helper function (chains multiple functions left-to-right):
from functools import reduce

def pipe(*functions):
  return lambda data: reduce(lambda acc, fn: fn(acc), functions, data)

create_slug = pipe(remove_spaces, to_lowercase, replace_spaces_with_dashes)
print("Composed slug (piped):", create_slug(raw_title))  # Output: functional-programming-in-python


# ==============================================================================
# 5. Recursive Functions
# ==============================================================================
# In FP, iteration is implemented through recursion as opposed to for and while loops.
# Recursive functions repeatedly call themselves until a specified base case is met.
# Conceptually, this technique breaks down a problem into smaller pieces, contributes to the removal
# of side effects, and improves readability.

# Example A: Summing a list recursively (without loops or mutable accumulator variables)
def recursive_sum(numbers):
  if not numbers:  # Base case: empty list
    return 0
  return numbers + recursive_sum(numbers[1:])  # Recursive step

print("Recursive sum:", recursive_sum())  # Output: 15

# Example B: Factorial recursively
def factorial(n):
  if n <= 1:  # Base case
    return 1
  return n * factorial(n - 1)  # Recursive step

print("Factorial of 5:", factorial(5))  # Output: 120
