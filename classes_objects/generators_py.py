# Python Generators

"""
In Python, a generator is a function or expression that will process a given iterable one 
object at a time, on demand. A generator will return a generator object, which can be cast as 
a list or some other data structure as appropriate.

Generators
Generators are a convenient means of employing iterator functionality within the syntax of a function 
or expression. One of the main advantages of generators is that they evaluate items on demand, 
which means only one item is in memory at a time in lieu of the entire sequence (as with a list).

A Generator Function
The following code shows the creation of a generator function. In the function definition, 
the yield statement is used to return or include an item in the final generator object.
"""
# <!-- Python notes formatting | Python generator functions and generator expressions with examples -->
# Generator Function Example
def return_evens(lst):
  for l in lst:
    if l % 2 == 0:
      yield l

eggs = [x for x in range(20)]

print(list(return_evens(eggs)))
# Output: [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]


# A Generator Expression
# The functionality in the previous example can alternatively be defined as an expression.
# A generator expression utilizes the same syntax as a list comprehension with parentheses framing the statement instead of square brackets.

eggs = [x for x in range(20)]  # a list comprehension

print(list((x for x in eggs if x % 2 == 0)))  # a generator expression


# ==============================================================================
# More Examples of Generator Functions and Generator Expressions
# ==============================================================================

# Example 1: Step-by-Step Iteration Using next()
# Generators produce items lazily (one at a time on demand) instead of storing the whole sequence in memory.
gen_evens = (x for x in range(10) if x % 2 == 0)

print(next(gen_evens))  # Output: 0
print(next(gen_evens))  # Output: 2
print(next(gen_evens))  # Output: 4


# Example 2: Passing Generator Expressions Directly to Built-in Functions
# When a generator expression is the only argument to a function like sum(), max(), or min(), extra parentheses are optional.
total_squares = sum(x ** 2 for x in range(1, 6))
print("Sum of squares (1 to 5):", total_squares)  # Output: 55

largest_odd = max(x for x in range(20) if x % 2 != 0)
print("Largest odd under 20:", largest_odd)  # Output: 19


# Example 3: Memory Efficiency Comparison (List Comprehension vs. Generator Expression)
import sys

list_comp = [x * 2 for x in range(10000)]
gen_exp = (x * 2 for x in range(10000))

print("List size in bytes:", sys.getsizeof(list_comp))       # Large memory footprint (~85,176 bytes)
print("Generator size in bytes:", sys.getsizeof(gen_exp))    # Tiny constant footprint (~200 bytes)


# Example 4: Generator Function with Multiple yield Statements & State Retention
def countdown(start):
  print("Starting countdown...")
  while start > 0:
    yield start
    start -= 1
  yield "Liftoff!"

for step in countdown(3):
  print(step)
# Output:
# Starting countdown...
# 3
# 2
# 1
# Liftoff!


# Example 5: Chaining / Pipelining Generators Together
# Generators can be connected in a pipeline to process data streams cleanly without intermediate lists.
raw_numbers = range(1, 11)
evens = (n for n in raw_numbers if n % 2 == 0)
doubled_evens = (n * 2 for n in evens)

print("Piped generator output:", list(doubled_evens))  # Output: [4, 8, 12, 16, 20]


# Example 6: Using 'yield from' to Delegate to Another Iterable or Generator
def combined_sequences():
  yield from range(1, 4)
  yield from ["A", "B", "C"]

print("Combined with yield from:", list(combined_sequences()))  # Output: [1, 2, 3, 'A', 'B', 'C']


# Example 7: Infinite Sequence Generator (ID Generator)
def id_generator(prefix="USER"):
  current_id = 1
  while True:
    yield f"{prefix}_{current_id:04d}"
    current_id += 1

ids = id_generator("EMP")
print(next(ids))  # Output: EMP_0001
print(next(ids))  # Output: EMP_0002
print(next(ids))  # Output: EMP_0003

