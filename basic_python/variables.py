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
name = "Alice"  # Stores a string (str)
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
user_name = "Alice"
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

global_var = "I am a global variable"


def scope_demo():
    local_var = "I am a local variable"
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


