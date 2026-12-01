"""
# ==============================================================================
# Python Built-in Data Structures: Lists vs. Tuples vs. Sets vs. Dictionaries
# ==============================================================================
#
# Feature          | List                  | Tuple                 | Set                   | Dictionary
# -----------------|-----------------------|-----------------------|-----------------------|-----------------------
# Syntax           | [1, 2, 3]             | (1, 2, 3)             | {1, 2, 3}             | {'a': 1, 'b': 2}
# Empty Creation   | [] or list()          | () or tuple()         | set()  (*NOT {}*)     | {} or dict()
# Single Element   | [1]                   | (1,)  (*comma req.*)  | {1}                   | {'a': 1}
# Ordered?         | Yes                   | Yes                   | No                    | Yes (Python 3.7+)
# Mutable?         | Yes                   | No                    | Yes (items immutable) | Yes (keys immutable)
# Duplicates?      | Allowed               | Allowed               | Not Allowed (unique)  | Keys: No | Values: Yes
# Indexing/Slicing | Yes (lst[0], lst[:2]) | Yes (tup[0], tup[:2]) | No (not subscriptable)| By Key (d['a'])
# Lookup Speed     | O(n) - Slow           | O(n) - Slow           | O(1) - Very Fast      | O(1) - Very Fast
# Hashable?        | No                    | Yes (if items hash.)  | No (use frozenset)    | No
# Primary Use Case | Dynamic sequences     | Fixed records / keys  | Unique items & math   | Key-value mappings
"""
# ==============================================================================
# Side-by-Side Runnable Code Comparison
# ==============================================================================

# 1. Creation
my_list = ["apple", "banana", "apple"]
my_tuple = ("apple", "banana", "apple")
my_set = {"apple", "banana", "apple"}          # Duplicate "apple" is automatically removed
my_dict = {"fruit1": "apple", "fruit2": "banana"}

print("List:", my_list)    # Output: ['apple', 'banana', 'apple']
print("Tuple:", my_tuple)  # Output: ('apple', 'banana', 'apple')
print("Set:", my_set)      # Output: {'apple', 'banana'}
print("Dict:", my_dict)    # Output: {'fruit1': 'apple', 'fruit2': 'banana'}


# 2. Accessing Elements
print("\nList index 0:", my_list)             # Output: apple
print("Tuple index 0:", my_tuple)           # Output: apple
print("Set membership ('apple' in set):", "apple" in my_set)  # Output: True (no index access)
print("Dict key 'fruit1':", my_dict["fruit1"]) # Output: apple


# 3. Mutability (Adding / Modifying Items)
my_list.append("cherry")                       # Allowed
# my_tuple.append("cherry")                    # AttributeError / TypeError (immutable)
my_set.add("cherry")                           # Allowed
my_dict["fruit3"] = "cherry"                   # Allowed

print("\nUpdated List:", my_list)
print("Updated Set:", my_set)
print("Updated Dict:", my_dict)


# 4. Choosing the Right Structure (Quick Rule of Thumb)
# - Use a LIST when order matters and you need to add, remove, or sort items frequently.
# - Use a TUPLE when data should never change (coordinates, RGB colors, DB rows, dict keys).
# - Use a SET when you need fast membership checks ('in'), unique items, or union/intersection math.
# - Use a DICT when you need fast lookups associating unique keys with values (JSON, configs, caches).

"""
# ===============================================================================================#
# ===============================================================================================#
# ===============================================================================================#
# ===============================================================================================#
"""
# <!-- Python notes formatting | Type conversion examples between lists, tuples, sets, and dictionaries -->
# ==============================================================================
# Converting Between Lists, Tuples, Sets, and Dictionaries in Python
# ==============================================================================
# Python provides built-in constructors — list(), tuple(), set(), and dict() —
# along with comprehensions and helper functions like zip() and enumerate()
# to convert data structures between one another.


# ==============================================================================
# 1. Converting FROM a List
# ==============================================================================
sample_list = ["a", "b", "c", "a"]

# List -> Tuple (preserves order and duplicates, makes immutable)
list_to_tuple = tuple(sample_list)
print("List -> Tuple:", list_to_tuple)  # Output: ('a', 'b', 'c', 'a')

# List -> Set (removes duplicates, order is not guaranteed)
list_to_set = set(sample_list)
print("List -> Set:", list_to_set)      # Output: {'a', 'b', 'c'}

# List -> Dictionary:
# Method A: From a list of 2-element tuples/pairs
pairs_list = [("name", "Ali"), ("age", 25), ("city", "Islamabad")]
pairs_to_dict = dict(pairs_list)
print("Pairs List -> Dict:", pairs_to_dict)  # Output: {'name': 'Ali', 'age': 25, 'city': 'Islamabad'}

# Method B: Using enumerate() to map index -> item
index_dict = dict(enumerate(["red", "green", "blue"]))
print("List -> Indexed Dict:", index_dict)   # Output: {0: 'red', 1: 'green', 2: 'blue'}

# Method C: Using dict.fromkeys() to give every item a default value
default_dict = dict.fromkeys(["read", "write", "execute"], False)
print("List -> Default Dict:", default_dict) # Output: {'read': False, 'write': False, 'execute': False}


# ==============================================================================
# 2. Converting FROM a Tuple
# ==============================================================================
sample_tuple = (10, 20, 30, 20)

# Tuple -> List (makes mutable so items can be added/removed/sorted)
tuple_to_list = list(sample_tuple)
print("\nTuple -> List:", tuple_to_list)  # Output:

# Tuple -> Set (extracts unique items)
tuple_to_set = set(sample_tuple)
print("Tuple -> Set:", tuple_to_set)      # Output: {10, 20, 30}

# Tuple -> Dictionary (from tuple of key-value pairs)
tuple_pairs = (("id", 101), ("status", "active"))
tuple_to_dict = dict(tuple_pairs)
print("Tuple Pairs -> Dict:", tuple_to_dict)  # Output: {'id': 101, 'status': 'active'}


# ==============================================================================
# 3. Converting FROM a Set
# ==============================================================================
sample_set = {"python", "java", "rust"}

# Set -> List
set_to_list = list(sample_set)
print("\nSet -> List:", set_to_list)      # Output: ['python', 'java', 'rust'] (order may vary)

# Set -> Tuple
set_to_tuple = tuple(sample_set)
print("Set -> Tuple:", set_to_tuple)    # Output: ('python', 'java', 'rust')

# Set -> Dictionary (using a dictionary comprehension or dict.fromkeys)
set_to_dict = {lang: len(lang) for lang in sample_set}
print("Set -> Dict:", set_to_dict)      # Output: {'python': 6, 'java': 4, 'rust': 4}


# ==============================================================================
# 4. Converting FROM a Dictionary
# ==============================================================================
sample_dict = {"apple": 120, "banana": 60, "mango": 150}

# Dictionary -> List (Default extracts KEYS only!)
dict_keys_list = list(sample_dict)                # Same as list(sample_dict.keys())
dict_vals_list = list(sample_dict.values())       # Extracts VALUES only
dict_items_list = list(sample_dict.items())       # Extracts (key, value) TUPLES

print("\nDict -> List (keys):", dict_keys_list)    # Output: ['apple', 'banana', 'mango']
print("Dict -> List (values):", dict_vals_list)   # Output:
print("Dict -> List (items):", dict_items_list)   # Output: [('apple', 120), ('banana', 60), ('mango', 150)]

# Dictionary -> Tuple
dict_keys_tuple = tuple(sample_dict)
dict_items_tuple = tuple(sample_dict.items())
print("Dict -> Tuple (keys):", dict_keys_tuple)   # Output: ('apple', 'banana', 'mango')
print("Dict -> Tuple (items):", dict_items_tuple) # Output: (('apple', 120), ('banana', 60), ('mango', 150))

# Dictionary -> Set
dict_keys_set = set(sample_dict)
dict_vals_set = set(sample_dict.values())
print("Dict -> Set (keys):", dict_keys_set)       # Output: {'apple', 'banana', 'mango'}
print("Dict -> Set (values):", dict_vals_set)     # Output: {120, 60, 150}


# ==============================================================================
# 5. Combining Two Sequences into a Dictionary with zip()
# ==============================================================================
keys = ["username", "role", "verified"]
values = ["sara_k", "Admin", True]

combined_dict = dict(zip(keys, values))
print("\nTwo Lists zipped -> Dict:", combined_dict)
# Output: {'username': 'sara_k', 'role': 'Admin', 'verified': True}

# Reversing the process: Unzipping a Dictionary back into two separate tuples/lists
unzipped_keys, unzipped_vals = zip(*combined_dict.items())
print("Unzipped keys:", list(unzipped_keys))      # Output: ['username', 'role', 'verified']
print("Unzipped values:", list(unzipped_vals))    # Output: ['sara_k', 'Admin', True]

# ==============================================================================
# 6. Practical Trick: Deduplicating a List While Preserving Original Order
# ==============================================================================
# Note: list(set(items)) removes duplicates, but loses original order.
# Converting via dict.fromkeys() removes duplicates AND preserves insertion order:
ordered_dups = [3, 1, 2, 3, 4, 1, 5]
unique_ordered = list(dict.fromkeys(ordered_dups))
print("\nDeduplicated while keeping order:", unique_ordered)  # Output: [3, 1, 2, 4, 5]



