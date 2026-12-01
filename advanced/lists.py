# <!-- Python notes formatting | Python lists, stacks, queues, and all list methods with code examples -->
# Python Lists
"""
# A list in Python is a sequence data type used for storing 
# a comma-separated collection of objects in a single variable.
# Lists are always ordered and can contain different types of objects 
# (strings, integers, booleans, etc.).
# Since they are mutable data types, lists are a good choice for dynamic data 
# (that may be added or removed over time).

"""

# ==============================================================================
# 1. Syntax & Creating Lists
# ==============================================================================

# With square brackets
list_a = []

# With built-in function
list_b = list()

# Lists can either be defined with square brackets ([]) or with the built-in list() constructor method.
# In any case, the values initially passed to the new list must be comma-separated.
# The following example showcases how lists can hold items of the same type or a mix of different types:

list_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
list_2 = ["one", 2, "3"]

# Creating lists from other iterables using list():
chars_from_string = list("Python")       # ['P', 'y', 't', 'h', 'o', 'n']
nums_from_range = list(range(1, 6))      # [1, 2, 3, 4, 5]
from_tuple = list((10, 20, 30))          # [10, 20, 30]


# ==============================================================================
# 2. Indexing, Slicing, and Updating Lists
# ==============================================================================
colors = ["red", "green", "blue", "yellow", "purple"]

# Positive and negative indexing
print("First item:", colors[0])          # Output: red
print("Last item:", colors[-1])          # Output: purple

# Slicing [start:stop:step]
print("Slice [1:4]:", colors[1:4])       # Output: ['green', 'blue', 'yellow']
print("Every 2nd item:", colors[::2])    # Output: ['red', 'blue', 'purple']

# Modifying elements (Lists are mutable)
colors[1] = "emerald"
print("Modified list:", colors)          # Output: ['red', 'emerald', 'blue', 'yellow', 'purple']


# ==============================================================================
# 3. Stacks and Queues
# ==============================================================================

# A. Stacks (LIFO - Last-In, First-Out)
# Stacks follow a “last-in, first-out” insertion order.
# This behavior can be showcased with the .append() and .pop() methods for adding to and removing from the top of the stack:

stack_example = ["a", "b", "c"]
print("\nInitial stack:", stack_example)
# Output: ['a', 'b', 'c']

stack_example.append(1)
stack_example.append(2)
stack_example.append(3)
print("Stack after pushes:", stack_example)
# Output: ['a', 'b', 'c', 1, 2, 3]

stack_example.pop()
stack_example.pop()
print("Stack after pops:", stack_example)
# Output: ['a', 'b', 'c', 1]


# B. Queues (FIFO - First-In, First-Out)
# Queues follow a “first-in, first-out” insertion order and also utilize the .append() and .pop() methods:

queue_example = ["a", "b", "c"]
print("\nInitial queue:", queue_example)
# Output: ['a', 'b', 'c']

queue_example.append(1)
queue_example.append(2)
print("Queue after enqueues:", queue_example)
# Output: ['a', 'b', 'c', 1, 2]

queue_example.pop(0)
print("Queue after dequeue:", queue_example)
# Output: ['b', 'c', 1, 2]

# While using a list as a queue is possible, it is not efficient because applying .pop(0) to the first item
# requires shifting all remaining items by one spot and reassigning indices (O(n) time).
# Instead, a deque object from the collections module should be used to efficiently add/remove from a queue (O(1) time):

from collections import deque

efficient_queue = deque(["a", "b", "c"])
efficient_queue.append(1)
efficient_queue.append(2)
removed_first = efficient_queue.popleft()  # Fast O(1) removal from the left
print("Efficient deque after popleft:", list(efficient_queue), "| Removed:", removed_first)


# ==============================================================================
# 4. All Built-in List Methods with Examples
# ==============================================================================

# 1. .append(item)
# Adds a single item to the end of a list in Python.
fruits = ["apple", "banana"]
fruits.append("cherry")
print("\n1. append():", fruits)  # Output: ['apple', 'banana', 'cherry']


# 2. .extend(iterable)
# Adds the elements of an iterable (like a list, tuple, or string) to the end of the current list.
fruits.extend(["mango", "grape"])
print("2. extend():", fruits)    # Output: ['apple', 'banana', 'cherry', 'mango', 'grape']


# 3. .insert(index, item)
# Adds an element to a specific index in a list (shifts existing elements to the right).
fruits.insert(1, "orange")
print("3. insert():", fruits)    # Output: ['apple', 'orange', 'banana', 'cherry', 'mango', 'grape']


# 4. .remove(value)
# Removes the first occurrence of an item from a list by passing in its value.
# (Raises ValueError if the item is not found).
fruits.remove("banana")
print("4. remove():", fruits)    # Output: ['apple', 'orange', 'cherry', 'mango', 'grape']


# 5. .pop([index])
# Removes an element at the specified position from a list and returns it.
# If no index is specified, removes and returns the last item.
last_fruit = fruits.pop()
second_fruit = fruits.pop(1)
print("5. pop():", fruits, "| Popped:", last_fruit, "and", second_fruit)


# 6. .index(value, [start, end])
# Returns the index of the first occurrence of a specified element in a list.
numbers = [10, 20, 30, 20, 40, 20]
first_20_idx = numbers.index(20)
next_20_idx = numbers.index(20, 2)  # Search starting from index 2
print("6. index(): First 20 at", first_20_idx, "| Next 20 at", next_20_idx)  # Output: 1 and 3


# 7. .count(value)
# Returns the number of occurrences of a specified element in a list.
count_of_20 = numbers.count(20)
print("7. count(): 20 appears", count_of_20, "times")  # Output: 3


# 8. .sort(key=None, reverse=False)
# Sorts the elements of a list IN PLACE in ascending or descending order.
scores = [88, 95, 72, 100, 84]
scores.sort()
print("8a. sort() ascending:", scores)    # Output: [72, 84, 88, 95, 100]

scores.sort(reverse=True)
print("8b. sort() descending:", scores)   # Output: [100, 95, 88, 84, 72]

# Custom sorting using 'key':
words = ["banana", "pie", "apple", "kiwi"]
words.sort(key=len)
print("8c. sort() by length:", words)     # Output: ['pie', 'kiwi', 'apple', 'banana']


# 9. .reverse()
# Reverses the elements in the list IN PLACE.
letters = ["x", "y", "z"]
letters.reverse()
print("9. reverse():", letters)  # Output: ['z', 'y', 'x']


# 10. .copy()
# Returns a shallow copy of a list (modifying the copy does not affect the original top-level list).
original = [1, 2, 3]
cloned = original.copy()
cloned.append(4)
print("10. copy(): Original =", original, "| Cloned =", cloned)


# 11. .clear()
# Removes all items from the list, leaving it empty [].
cloned.clear()
print("11. clear(): Cloned after clear =", cloned)  # Output: []


# ==============================================================================
# 5. More Possible Operations & Patterns with Lists
# ==============================================================================

# Concatenation (+) and Repetition (*)
combined = [1, 2] + [3, 4]        # [1, 2, 3, 4]
repeated = ["Hi"] * 3             # ['Hi', 'Hi', 'Hi']

# Membership testing (in / not in)
print("\nIs 'apple' in fruits?:", "apple" in fruits)

# Unpacking list elements
coordinates = [10, 20, 30]
x, y, z = coordinates
first, *rest = [100, 200, 300, 400]
print("Unpacked:", x, y, z, "| First & Rest:", first, rest)

# Nested Lists (2D Matrix)
grid = [[1,2,3],[4,5,6],
  [7, 8, 9]
]
print("Center element of 3x3 grid:", grid[1][1])  # Output: 5
