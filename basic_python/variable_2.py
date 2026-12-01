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
