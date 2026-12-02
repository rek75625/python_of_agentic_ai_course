# a, b, c = 1, 2, 3

# # Assigning the same value to multiple variables at once
# # Valid variable names:
# my_var = 1
# _myvar = 2
# myVar3 = 3
# MAX_CONNECTIONS = 100  # Constant naming convention

# # Case sensitivity demonstration:
# num = 10
# Num = 20
# NUM = 30

# print("\n--- 4. Naming Conventions & Case Sensitivity ---")
# print("Valid vars:", my_var, _myvar, myVar3, "| Constant:", MAX_CONNECTIONS)
# print("Case-sensitive vars (num, Num, NUM):", num, Num, NUM)

# swap_x = 10
# swap_y = 20

# swap_x, swap_y = swap_y, swap_x

# print("\n--- 6. Swapping Variables ---")
# print("swap_x =", swap_x)  # Output: swap_x = 20
# print("swap_y =", swap_y)  # Output: swap_y = 10

# x = 10
# y = x  # y references the exact same integer object as x 

# print(f"Initial -> x={x} (id: {id(x)}), y={y} (id: {id(y)})")
# print("Do x and y point to the same object?:", x is y)  # True

# x = x + 5
# print(f"After x += 5 -> x={x} (id: {id(x)}), y={y} (id: {id(y)})")
# print("Do x and y still point to the same object?:", x is y)  # False

# Strings behave the exact same way
# greeting = "Hello"
# print(f"\nOriginal string: '{greeting}' (id: {id(greeting)})")
# greeting += " World"  # Creates a new string object
# print(f"Modified string: '{greeting}' (id: {id(greeting)})")

# list_a = [1, 2, 3]
# list_b = list_a  # Aliasing: list_b points to the EXACT same list in memory

# print(f"Initial -> list_a={list_a} (id: {id(list_a)})")
# print(f"Initial -> list_b={list_b} (id: {id(list_b)})")

# import copy

# print("\n--- 4. Copying Mutable Objects Safely ---")

# original = [[1, 2], [3, 4]]

# # Shallow copy: copies outer list, but inner lists still share references
# shallow = original.copy()

# # Deep copy: recursively copies everything so nothing is shared
# deep = copy.deepcopy(original)

# original[0][0] = 999  # Mutate an inner nested element

# print("Original:", original)  # [[999, 2], [3, 4]]
# print("Shallow: ", shallow)  # [[999, 2], [3, 4]] <-- Affected!
# print("Deep:    ", deep)  # [[1, 2], [3, 4]]   <-- Completely independent!

# def modify_data(num, items):
#     num += 100  # Creates a new local int; does NOT affect caller's int
#     items.append("New")  # Mutates caller's list in place!


# my_num = 5
# my_list = ["Old"]

# modify_data(my_num, my_list)
# print("After function call -> my_num:", my_num)  # Still 5
# print("After function call -> my_list:", my_list)  # ['Old', 'New']

print("\n--- 6. Mutable Default Argument Trap ---")


# BAD: Default list is created ONCE when function is defined, not on each call
# def add_item_buggy(item, target=[]):
#     target.append(item)
#     return target


# print("Buggy call 1:", add_item_buggy("Apple"))  # ['Apple']
# print("Buggy call 2:", add_item_buggy("Banana"))  # ['Apple', 'Banana'] (Unexpected!)

# my_string = """This is a multi-line string."""
# print(my_string)  # Output: This is a multi-line string.

# city = "Lahore"
# new_city = "B" + city[1:]
# print(new_city)  # Output: Bahore
# print(city)      # Output: Lahore (Original remains unchanged)

# language = "Python"

# print(language[-1])    # 'n' (Last character)
# print(language[-2:])   # 'on' (Last two characters)
# print(language[::-1])  # 'nohtyP' (Reverses the entire string!)

# names = ["Ali", "Ahmed", "Sara"]
# print(list(enumerate(names)))
# # Output: [(0, 'Ali'), (1, 'Ahmed'), (2, 'Sara')]

# # Example 2
# colors = ["Red", "Green"]
# print(list(enumerate(colors, start=1)))
# # Output: [(1, 'Red'), (2, 'Green')]

# # Example 3
# fruits = ["Apple", "Mango", "Banana"]
# for index, fruit in enumerate(fruits):
#     print(index, fruit)

# # Example 1
# exec("print('Hello World')")
# # Output: Hello World

# # Example 2
# exec("x = 10\nprint(x)")
# # Output: 10

# # Example 3
# exec("a = 5\nb = 10\nprint(a + b)")
# Output: 15

# word = "purple"
# languages = ("Python", "JavaScript", "Go")

# print(isinstance(word, str)) # Output: True
# print(isinstance(languages, list)) # Output: False
# print(isinstance(languages, tuple)) # Output: True