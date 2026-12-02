# Python Variables

"""
# Python variables help in storing data that can be used and manipulated throughout a program.
# Unlike some other languages, Python doesn’t require explicit declaration of a variable’s data type.
# Whether storing a number, a string of text, or even a complex data structure like a list,
# variables act as containers for that information, allowing code to reference and reuse it.

# ==========================================
# 1. Creating Python Variables
# ==========================================
# The assignment operator (=) is used to create a Python variable.
# Python automatically infers the type of data being assigned.
"""

x = 10  # Stores an integer (int)
name = "Rehmat"  # Stores a string (str)
is_active = True  # Stores a Boolean value (bool)
price = 19.99  # Stores a floating-point number (float)
skills = ["Python", "SQL"]  # Stores a list (list)

print("--- 1. Creating Variables ---")
print("x:", x, "| type:", type(x).__name__)
print("name:", name, "| type:", type(name).__name__)
print("is_active:", is_active, "| type:", type(is_active).__name__)


# ==========================================
# 2. Modifying & Reassigning Python Variables (Dynamic Typing)
# ==========================================
# The assignment operator (=) can also be used to change the value (and even data type)
# of a Python variable after its creation.

score = 10
print("\n--- 2. Modifying Variables ---")
print("Initial score:", score)

score = 15  # Changing the value
print("Updated score:", score)

score = "Fifteen"  # Dynamic typing allows reassigning to a different data type
print("Reassigned score (str):", score)


# ==========================================
# 3. Multiple Assignment & Unpacking
# ==========================================
# Assigning multiple variables in a single line
a, b, c = 1, 2, 3

# Assigning the same value to multiple variables at once
status_1 = status_2 = status_3 = "Pending"

# Unpacking a collection into variables
coordinates = (40.7128, -74.0060)
latitude, longitude = coordinates

print("\n--- 3. Multiple Assignment & Unpacking ---")
print("a, b, c:", a, b, c)
print("Statuses:", status_1, status_2, status_3)
print(f"Latitude: {latitude}, Longitude: {longitude}")


# ==========================================
# 4. Python Variable Naming Conventions
# ==========================================
# Rules to follow while naming Python variables:
# 1. A variable name must begin with a letter or the underscore (_) character. It cannot start with a number.
# 2. A variable name can only include alpha-numeric characters and underscores (A-z, 0-9, and _).
# 3. Variable names are case-sensitive (num, Num, and NUM are three different variables).
# 4. Avoid using Python reserved keywords (e.g., if, while, class, for, def).
# 5. Follow PEP 8 style guidelines: use snake_case (lowercase_with_underscores) for regular variables
#    and UPPER_SNAKE_CASE for constants.

# Valid variable names:
my_var = 1
_myvar = 2
myVar3 = 3
MAX_CONNECTIONS = 100  # Constant naming convention

# Case sensitivity demonstration:
num = 10
Num = 20
NUM = 30

print("\n--- 4. Naming Conventions & Case Sensitivity ---")
print("Valid vars:", my_var, _myvar, myVar3, "| Constant:", MAX_CONNECTIONS)
print("Case-sensitive vars (num, Num, NUM):", num, Num, NUM)

# Invalid variable names (kept commented out because they cause SyntaxError):
# 3var = 10     # Starts with a number (invalid)
# my-var = 20   # Contains a hyphen (invalid)
# if = "hello"  # 'if' is a reserved keyword (invalid)


# ==========================================
# 5. Example 1: Basic Arithmetic & Shorthand Assignment
# ==========================================
# Adding and manipulating numeric variables
val_a = 5
val_b = 3

sum_result = val_a + val_b
val_a += 10  # Augmented assignment (equivalent to: val_a = val_a + 10)

print("\n--- 5. Basic Arithmetic ---")
print("Sum:", sum_result)  # Output: Sum: 8
print("val_a after += 10:", val_a)  # Output: 15


# ==========================================
# 6. Example 2: Swapping Python Variables
# ==========================================
# Python makes it easy to swap values between two variables without a temporary variable
swap_x = 10
swap_y = 20

swap_x, swap_y = swap_y, swap_x

print("\n--- 6. Swapping Variables ---")
print("swap_x =", swap_x)  # Output: swap_x = 20
print("swap_y =", swap_y)  # Output: swap_y = 10


# ==========================================
# 7. Example 3: Using Python Variables in Strings (f-strings)
# ==========================================
# Python variables can be embedded directly within strings using f-strings (Python 3.6+)
user_name = "King Imran Khan"
user_age = 30

print("\n--- 7. Variables in f-strings ---")
print(f"My name is {user_name} and I am {user_age} years old.")


# ==========================================
# 8. Four Types of Variables by Scope (Local, Global, Instance, Class)
# ==========================================
# - Global variables: Declared outside all functions and accessible throughout the program.
# - Local variables: Declared inside a function and accessible only within that function.
# - Class variables: Shared across all instances of a class.
# - Instance variables: Belong to a specific object created from a class.

global_var = "I am a global leader Imran Khan"


def scope_demo():
    local_var = "I am a local follower of Imran Khan"
    print("Inside function ->", global_var)
    print("Inside function ->", local_var)


class Student:
    # Class variable (shared across all Student instances)
    school_name = "Python Academy"

    def __init__(self, student_name, grade):
        # Instance variables (unique to each Student object)
        self.student_name = student_name
        self.grade = grade


print("\n--- 8. Variable Scopes (Global, Local, Class, Instance) ---")
scope_demo()

s1 = Student("Bob", "A")
s2 = Student("Charlie", "B+")
print(f"{s1.student_name} attends {s1.school_name} (Grade: {s1.grade})")
print(f"{s2.student_name} attends {s2.school_name} (Grade: {s2.grade})")


# ==========================================
# 9. Optional Type Hinting (Python 3.5+)
# ==========================================
# Python uses dynamic typing, so declaring types is optional,
# but type hints can be added for better readability and editor support.
course_title: str = "Python Basics"
total_lessons: int = 24
completion_rate: float = 0.85

print("\n--- 9. Optional Type Hinting ---")
print(f"Course: {course_title} | Lessons: {total_lessons} | Progress: {completion_rate:.0%}")


# Mutable vs. Immutable Variable References in Python

"""
# In Python, variables do not store values directly—they store references (pointers)
# to objects in memory. You can inspect an object's unique memory address using id().
#
# - Immutable Objects: Cannot be changed after creation (int, float, str, bool, tuple, frozenset).
#   Modifying an immutable variable creates a brand-new object in memory and updates the reference.
# - Mutable Objects: Can be modified in place after creation (list, dict, set, bytearray).
#   Modifying a mutable object keeps the same memory address (id), affecting all variables referencing it.


"""

# ==========================================
# 1. Immutable Objects (int, str, tuple)
# ==========================================
print("--- 1. Immutable References (int & str) ---")

x = 10
y = x  # y references the exact same integer object as x

print(f"Initial -> x={x} (id: {id(x)}), y={y} (id: {id(y)})")
print("Do x and y point to the same object?:", x is y)  # True

# Modifying x creates a NEW int object in memory; y remains unchanged
x = x + 5
print(f"After x += 5 -> x={x} (id: {id(x)}), y={y} (id: {id(y)})")
print("Do x and y still point to the same object?:", x is y)  # False

# Strings behave the exact same way
greeting = "Hello"
print(f"\nOriginal string: '{greeting}' (id: {id(greeting)})")
greeting += " World"  # Creates a new string object
print(f"Modified string: '{greeting}' (id: {id(greeting)})")


# ==========================================
# 2. Mutable Objects (list, dict, set)
# ==========================================
print("\n--- 2. Mutable References (list) ---")

list_a = [1, 2, 3]
list_b = list_a  # Aliasing: list_b points to the EXACT same list in memory

print(f"Initial -> list_a={list_a} (id: {id(list_a)})")
print(f"Initial -> list_b={list_b} (id: {id(list_b)})")

# Modifying list_a in place mutates the shared object at the same memory address
list_a.append(4)
print(f"\nAfter list_a.append(4):")
print(f"list_a={list_a} (id: {id(list_a)})")
print(f"list_b={list_b} (id: {id(list_b)})  <-- list_b also changed!")


# ==========================================
# 3. Reassignment vs. In-Place Mutation
# ==========================================
print("\n--- 3. Reassignment vs. In-Place Mutation ---")

nums = [10, 20]
print(f"Start: nums={nums} (id: {id(nums)})")

# In-place mutation (+= on a list modifies the existing object)
nums += [30]
print(f"After nums +=: nums={nums} (id: {id(nums)})  <-- Same ID")

# Reassignment (= creates a brand-new list object)
nums = nums + [40]
print(f"After nums = nums +: nums={nums} (id: {id(nums)})  <-- New ID")


# ==========================================
# 4. Avoiding Unintended Side Effects (Shallow vs. Deep Copy)
# ==========================================
import copy

print("\n--- 4. Copying Mutable Objects Safely ---")

original = [[1, 2], [3, 4]]

# Shallow copy: copies outer list, but inner lists still share references
shallow = original.copy()

# Deep copy: recursively copies everything so nothing is shared
deep = copy.deepcopy(original)

original[0][0] = 999  # Mutate an inner nested element

print("Original:", original)  # [[999, 2], [3, 4]]
print("Shallow: ", shallow)  # [[999, 2], [3, 4]] <-- Affected!
print("Deep:    ", deep)  # [[1, 2], [3, 4]]   <-- Completely independent!


# ==========================================
# 5. Function Arguments (Pass-by-Object-Reference)
# ==========================================
print("\n--- 5. Function Arguments Behavior ---")


def modify_data(num, items):
    num += 100  # Creates a new local int; does NOT affect caller's int
    items.append("New")  # Mutates caller's list in place!


my_num = 5
my_list = ["Old"]

modify_data(my_num, my_list)
print("After function call -> my_num:", my_num)  # Still 5
print("After function call -> my_list:", my_list)  # ['Old', 'New']


# ==========================================
# 6. The Mutable Default Argument Trap (Common Bug!)
# ==========================================
print("\n--- 6. Mutable Default Argument Trap ---")


# BAD: Default list is created ONCE when function is defined, not on each call
def add_item_buggy(item, target=[]):
    target.append(item)
    return target


print("Buggy call 1:", add_item_buggy("Apple"))  # ['Apple']
print("Buggy call 2:", add_item_buggy("Banana"))  # ['Apple', 'Banana'] (Unexpected!)


# GOOD: Use None as default and create a fresh list inside the function
def add_item_safe(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target


print("Safe call 1: ", add_item_safe("Apple"))  # ['Apple']
print("Safe call 2: ", add_item_safe("Banana"))  # ['Banana']

"""
(Note: This applies to all mutable defaults like dictionaries {}, sets set(), 
or custom objects—never use them as default parameter values.)
"""