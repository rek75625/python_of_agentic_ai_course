# How a Tuple Behaves When It Holds Mutable Items
# A tuple itself is immutable—meaning you cannot add, remove, or replace the object
# references stored inside its slots.
# However, a tuple only stores *references* to objects. If one of those slots points to
# a mutable object (like a list or dict), that inner object can still be modified in place!


# ==========================================
# 1. Modifying a Mutable Element Inside a Tuple
# ==========================================
print("--- 1. Mutating a List Inside a Tuple ---")

# Index 0 is an int (immutable), Index 1 is a list (mutable)
mixed_tuple = (10, ["Alice", "Bob"])

print(f"Initial tuple: {mixed_tuple}")
print(f"Tuple ID:      {id(mixed_tuple)}")
print(f"Inner list ID: {id(mixed_tuple[1])}")

# You CANNOT reassign a slot in the tuple (raises TypeError):
# mixed_tuple[0] = 20          # TypeError: 'tuple' object does not support item assignment
# mixed_tuple[1] = ["Charlie"] # TypeError: 'tuple' object does not support item assignment

# You CAN mutate the list that the tuple references:
mixed_tuple[1].append("Charlie")

print(f"\nAfter appending to inner list: {mixed_tuple}")
print(f"Tuple ID (unchanged):          {id(mixed_tuple)}")
print(f"Inner list ID (unchanged):     {id(mixed_tuple[1])}")


# ==========================================
# 2. The '+=' Gotcha on a List Inside a Tuple
# ==========================================
# Using += on a mutable item inside a tuple both mutates the list AND attempts to
# reassign the result back into the tuple slot—raising a TypeError after mutating!
print("\n--- 2. The '+=' Trap Inside a Tuple ---")

trap_tuple = ("ID-1", [1, 2])
print("Before += :", trap_tuple)

try:
    trap_tuple[1] += [3, 4]
except TypeError as err:
    print("Caught error:", err)

# Even though TypeError was raised, the list was STILL modified in place!
print("After +=  :", trap_tuple)  # ('ID-1', [1, 2, 3, 4])


# ==========================================
# 3. Hashability Rule (Using Tuples as Dict Keys or Set Items)
# ==========================================
# A tuple is only hashable (and usable as a dictionary key or set element) if ALL
# of its elements are recursively immutable.
print("\n--- 3. Hashability Check ---")

pure_tuple = (1, "Python", (2, 3))
impure_tuple = (1, ["Python"])

print("Hash of pure_tuple:", hash(pure_tuple))  # Works!

try:
    hash(impure_tuple)
except TypeError as err:
    print("Hash of impure_tuple failed:", err)  # unhashable type: 'list'

"""
###########################################################################################
###########################################################################################
###########################################################################################
"""


# <!-- Python notes formatting | Python tuples, creation, indexing, operations, and extra examples -->
# Python Tuples

"""
# A tuple in Python is an immutable, ordered collection of elements.
# Tuples are similar to lists, but unlike lists, they cannot be changed after their creation (i.e., they are immutable).
# Tuples can hold elements of different data types and are defined by enclosing the elements in parentheses.
#
# Tuples are commonly used in Python for returning multiple values from functions, as dictionary keys
# (when they contain only immutable elements), and for representing fixed collections of data that should
# not be modified, such as days of the week or coordinates. Their immutability makes them more memory efficient
# and faster than lists for large data.


# ==============================================================================
# Key Characteristics of Tuples
# ==============================================================================
# - Ordered: Elements in a tuple maintain a defined order, which can be accessed by index.
# - Immutable: Once created, elements in a tuple cannot be added, removed, or modified.
# - Heterogeneous: A tuple can contain elements of different data types, including other tuples.
# - Indexed: Elements in a tuple can be accessed using zero-based indexing.
# - Nestable: Tuples can contain other tuples, creating nested structures.
# - Iterable: Tuples can be iterated through using loops.
"""

# ==============================================================================
# 1. Creating Tuples
# ==============================================================================

# A. Using Parentheses
# The most common way to create a tuple is by placing elements inside parentheses (), separated by commas:
mixed_tuple = (1, "Hello", 3.14, True)
print("Mixed tuple:", mixed_tuple)
# Output: (1, 'Hello', 3.14, True)

# B. Without Parentheses (Tuple Packing)
# Python allows tuple creation without parentheses, simply by separating items with commas. This is known as tuple packing:
coordinates = 10.5, 20.7, 30.9
print("Packed tuple:", coordinates)
print("Type:", type(coordinates))
# Output: (10.5, 20.7, 30.9)
# <class 'tuple'>

# C. Empty Tuple
# To create an empty tuple, use empty parentheses ():
empty_tuple = ()
empty_tuple_alt = tuple()
print("Empty tuple:", empty_tuple, empty_tuple_alt)
print("Type:", type(empty_tuple))
# Output: () ()
# <class 'tuple'>

# D. Single-Element Tuple
# Creating a tuple with just one element requires a trailing comma, otherwise, Python interprets it as a regular expression in parentheses:
not_a_tuple = (42)
print("Not a tuple:", not_a_tuple, type(not_a_tuple))
# Output: 42 <class 'int'>

single_element_tuple = (42,)
print("Single-element tuple:", single_element_tuple, type(single_element_tuple))
# Output: (42,) <class 'tuple'>

# E. Using the tuple() Constructor
# The tuple() function can convert other iterable objects like lists, strings, or dictionaries (keys) into tuples:
tuple_from_list = tuple([1, 2, 3, 4])
tuple_from_string = tuple("Python")
tuple_from_range = tuple(range(5))
tuple_from_dict = tuple({"a": 1, "b": 2})

print("From list:", tuple_from_list)      # Output: (1, 2, 3, 4)
print("From string:", tuple_from_string)  # Output: ('P', 'y', 't', 'h', 'o', 'n')
print("From range:", tuple_from_range)    # Output: (0, 1, 2, 3, 4)
print("From dict keys:", tuple_from_dict) # Output: ('a', 'b')


# ==============================================================================
# 2. Accessing Tuple Elements
# ==============================================================================

# A. Using Positive Indexing (starts at 0)
colors = ('red', 'green', 'blue', 'yellow', 'purple')
print("\nFirst element (index 0):", colors[0])  # Output: red
print("Third element (index 2):", colors[2])  # Output: blue

# B. Using Negative Indexing (-1 is last element)
print("Last element (index -1):", colors[-1])       # Output: purple
print("Third-to-last (index -3):", colors[-3])      # Output: blue


# ==============================================================================
# 3. Tuple Operations
# ==============================================================================

# A. Concatenation (+)
tuple1 = (1, 2, 3)
tuple2 = ('a', 'b', 'c')
concatenated = tuple1 + tuple2
print("\nConcatenated:", concatenated)
# Output: (1, 2, 3, 'a', 'b', 'c')

# B. Repetition (*)
repeated = (1, 2, 3) * 3
print("Repeated:", repeated)
# Output: (1, 2, 3, 1, 2, 3, 1, 2, 3)

# C. Membership Testing (in / not in)
fruits = ('apple', 'banana', 'orange', 'grape')
print("'banana' in fruits:", 'banana' in fruits)  # Output: True
print("'mango' in fruits:", 'mango' in fruits)    # Output: False

# D. Slicing of Tuple: tuple[start:stop:step]
numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
print("Slice [2:7]:", numbers[2:7])    # Output: (2, 3, 4, 5, 6)
print("Slice [::2]:", numbers[::2])    # Output: (0, 2, 4, 6, 8)
print("Reversed [::-1]:", numbers[::-1]) # Output: (9, 8, 7, 6, 5, 4, 3, 2, 1, 0)


# ==============================================================================
# 4. Deleting a Tuple
# ==============================================================================
# Since tuples are immutable, individual elements cannot be deleted.
# However, the entire tuple variable can be deleted using the del keyword:
temp_coords = (10.5, 20.7, 30.9)
del temp_coords
# print(temp_coords)  # This would raise a NameError


# ==============================================================================
# 5. More Possible Tuple Examples & Built-in Methods
# ==============================================================================

# Example A: Built-in Tuple Methods (.count() and .index())
# Tuples have only two built-in methods because they are immutable:
sample = (10, 20, 30, 20, 40, 20)
print("\nCount of 20:", sample.count(20))          # Output: 3
print("First index of 20:", sample.index(20))    # Output: 1
print("Index of 20 after index 2:", sample.index(20, 2))  # Output: 3

# Example B: Tuple Unpacking & Extended Unpacking (*)
person = ("Alice", 28, "Engineer", "Islamabad")
name, age, *other_details = person
print(f"\nUnpacked -> Name: {name}, Age: {age}, Other: {other_details}")

# Swapping variables cleanly using tuple packing/unpacking:
x, y = 5, 10
x, y = y, x
print(f"Swapped values -> x: {x}, y: {y}")  # Output: x: 10, y: 5

# Example C: Tuples as Dictionary Keys (Since tuples are immutable and hashable)
locations = {
  (33.6844, 73.0479): "Islamabad",
  (40.7128, -74.0060): "New York"
}
print("\nCity at (33.6844, 73.0479):", locations[(33.6844, 73.0479)])

# Example D: Returning Multiple Values from a Function
def get_stats(values):
  return min(values), max(values), sum(values) / len(values)

lowest, highest, average = get_stats([10, 20, 30, 40])
print(f"\nStats -> Min: {lowest}, Max: {highest}, Avg: {average}")

# Example E: Immutability Nuance (Mutable objects inside an immutable tuple)
# You cannot reassign tuple elements, EXCEPT if an element itself is mutable (like a list):
nested_tuple = (1, 2, ["a", "b"])
# nested_tuple[0] = 99       # Raises TypeError: 'tuple' object does not support item assignment
nested_tuple[2].append("c")  # Allowed because the list inside is mutable
print("\nTuple with mutated inner list:", nested_tuple)  # Output: (1, 2, ['a', 'b', 'c'])

# Example F: Named Tuples (Readable field names with tuple immutability)
from collections import namedtuple

RGB = namedtuple("RGB", ["red", "green", "blue"])
sky_blue = RGB(135, 206, 235)
print("\nNamedTuple:", sky_blue, "| Red channel:", sky_blue.red)

