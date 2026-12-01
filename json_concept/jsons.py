# <!-- Python notes formatting | String and JSON conversions (str.join, str.split, json.dumps/loads, ast.literal_eval) -->
# ==============================================================================
# String & JSON Conversions for Lists, Tuples, Sets, and Dictionaries
# ==============================================================================
# Converting Python collections to and from strings or JSON is essential when
# storing data, reading user input, or working with APIs and configuration files.

import json
import ast


# ==============================================================================
# 1. Converting Collections <-> Plain Strings (str.join() and str.split())
# ==============================================================================
# Note: separator.join(iterable) requires all elements in the iterable to be strings.

# A. List / Tuple / Set -> String using .join()
words_list = ["Python", "is", "versatile"]
sentence = " ".join(words_list)
print("List -> String:", sentence)  # Output: Python is versatile

tags_tuple = ("coding", "tutorial", "notes")
csv_tags = ", ".join(tags_tuple)
print("Tuple -> String:", csv_tags) # Output: coding, tutorial, notes

unique_chars = {"A", "B", "C"}
joined_set = "-".join(sorted(unique_chars))
print("Set -> String:", joined_set) # Output: A-B-C

# Joining non-string items (e.g., integers) using a generator expression + str():
nums = [10, 20, 30]
num_string = " -> ".join(str(n) for n in nums)
print("Int List -> String:", num_string)  # Output: 10 -> 20 -> 30


# ==============================================================================
# ALL POSSIBLE EXAMPLES & VARIATIONS OF JOINING NON-STRINGS IN PYTHON
# ==============================================================================

# 1. Using map(str, iterable) (slightly faster and cleaner for simple conversions):
nums = [10, 20, 30]
print("Using map():", " -> ".join(map(str, nums)))  # Output: 10 -> 20 -> 30

# 2. Joining with a comma and space (CSV / readable format):
scores = [85, 92, 78]
print("Comma separated:", ", ".join(str(s) for s in scores))  # Output: 85, 92, 78

# 3. Joining with no separator (concatenating digits into one string):
digits = [1, 2, 3, 4]
print("No separator:", "".join(str(d) for d in digits))  # Output: 1234

# 4. Joining on new lines (\n):
ids = [101, 102, 103]
print("New lines:\n" + "\n".join(str(i) for i in ids))
# Output:
# 101
# 102
# 103

# 5. Joining mixed data types (int, float, bool, None):
mixed = [42, 3.14, True, None]
print("Mixed types:", " | ".join(str(item) for item in mixed))  # Output: 42 | 3.14 | True | None

# 6. Joining a tuple or set of numbers:
num_tuple = (5, 10, 15)
print("Tuple:", "-".join(map(str, num_tuple)))  # Output: 5-10-15

# 7. Joining dictionary keys or values:
prices = {"apple": 1.5, "banana": 0.75, "cherry": 2.0}
print("Dict values:", ", ".join(f"${v:.2f}" for v in prices.values()))  # Output: $1.50, $0.75, $2.00
print("Dict pairs:", "; ".join(f"{k}: {v}" for k, v in prices.items()))  # Output: apple: 1.5; banana: 0.75; cherry: 2.0

# 8. Filtering while joining (only even numbers):
values = [1, 2, 3, 4, 5, 6]
print("Evens only:", ", ".join(str(v) for v in values if v % 2 == 0))  # Output: 2, 4, 6

# 9. Formatting numbers while joining (e.g., zero-padding):
days = [1, 5, 12]
print("Zero-padded:", "-".join(f"{d:02d}" for d in days))  # Output: 01-05-12

# 10. Handling an empty list safely (returns an empty string without error):
empty_list = []
print("Empty list:", repr(" -> ".join(str(x) for x in empty_list)))  # Output: ''

# B. String -> List / Tuple / Set using .split() and constructors
raw_csv = "apple,banana,cherry,apple"

str_to_list = raw_csv.split(",")
str_to_tuple = tuple(raw_csv.split(","))
str_to_set = set(raw_csv.split(","))

print("\nString -> List:", str_to_list)    # Output: ['apple', 'banana', 'cherry', 'apple']
print("String -> Tuple:", str_to_tuple)  # Output: ('apple', 'banana', 'cherry', 'apple')
print("String -> Set:", str_to_set)      # Output: {'apple', 'banana', 'cherry'}


# C. Dictionary <-> String using .join() and comprehension
config = {"host": "localhost", "port": 8080, "debug": True}

dict_to_str = "; ".join(f"{k}={v}" for k, v in config.items())
print("\nDict -> String:", dict_to_str)  # Output: host=localhost; port=8080; debug=True

# Parsing "key=value; key=value" back into a Dictionary:
str_back_to_dict = dict(pair.split("=") for pair in dict_to_str.split("; "))
print("String -> Dict:", str_back_to_dict)  # Output: {'host': 'localhost', 'port': '8080', 'debug': 'True'}


# ==============================================================================
# 2. Converting Collections <-> JSON Strings (json.dumps() and json.loads())
# ==============================================================================
# JSON supports objects (dict), arrays (list), strings, numbers, booleans (true/false), and null (None).
# Important caveats:
# - Tuples are serialized into JSON arrays and load back as Python LISTS.
# - Sets are NOT directly JSON-serializable (must be converted to a list first).
# - JSON object keys MUST be strings (int/bool keys are converted to strings on dump).

import json
from datetime import datetime
from decimal import Decimal

# A. Python Dict / List / Tuple / Set -> JSON String (json.dumps)
payload = {
    "user": "Zain",
    "scores":88,                  # list -> JSON array
    "coordinates": (33.68, 73.04),       # tuple -> JSON array
    "roles": list({"editor", "viewer"}), # set converted to list -> JSON array
    "active": True,                      # True -> true
    "deleted_at": None                   # None -> null
}

# ==============================================================================
# ALL POSSIBLE EXAMPLES & VARIATIONS OF PYTHON -> JSON (json.dumps / json.dump)
# ==============================================================================

# 1. Basic conversion to compact JSON string:
json_str = json.dumps(payload)
print("Compact JSON:\n", json_str)
# Output: {"user": "Zain", "scores":, "coordinates": [33.68, 73.04], ...}

# 2. Pretty-printing with indentation (readable formatting):
pretty_json = json.dumps(payload, indent=4)
print("\nPretty JSON:\n", pretty_json)

# 3. Sorting dictionary keys alphabetically:
sorted_json = json.dumps(payload, indent=2, sort_keys=True)
print("\nSorted Keys JSON:\n", sorted_json)

# 4. Ultra-compact JSON (removes whitespace after commas and colons - ideal for APIs/networks):
minified_json = json.dumps(payload, separators=(",", ":"))
print("\nMinified JSON:\n", minified_json)

# 5. Preserving non-ASCII characters (e.g., Urdu, Arabic, emojis) instead of \uXXXX escapes:
unicode_data = {"city": "Islamabad", "urdu": "اسلام آباد", "emoji": "🇵🇰"}
print("\nASCII Escaped (default):", json.dumps(unicode_data))
print("UTF-8 Preserved:", json.dumps(unicode_data, ensure_ascii=False))

# 6. Handling non-serializable types (sets, datetime, Decimal) using the 'default' parameter:
complex_data = {
    "tags": {"python", "json"},
    "created_at": datetime(2026, 11, 30, 23, 1),
    "balance": Decimal("1500.75")
}

def custom_serializer(obj):
    if isinstance(obj, set):
        return list(obj)
    if isinstance(obj, datetime):
        return obj.isoformat()
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError(f"Type {type(obj)} not serializable")

print("\nCustom Serialized JSON:\n", json.dumps(complex_data, indent=2, default=custom_serializer))

# 7. Quick fallback using default=str (converts any unsupported object via str()):
print("\nFallback default=str:\n", json.dumps(complex_data, default=str))

# 8. Converting top-level Python primitives directly to JSON:
print("\nList to JSON:", json.dumps())          # Output:
print("Tuple to JSON:", json.dumps((1, 2, 3)))         # Output:
print("Bool to JSON:", json.dumps(False))              # Output: false
print("None to JSON:", json.dumps(None))               # Output: null

# 9. Writing directly to a .json file (json.dump instead of json.dumps):
with open("payload.json", "w", encoding="utf-8") as file:
    json.dump(payload, file, indent=4, ensure_ascii=False)

# 10. Reverse operation: JSON String -> Python Dict (json.loads):
parsed_back = json.loads(json_str)
print("\nParsed back user:", parsed_back["user"])      # Output: Zain



# B. JSON String -> Python Dict / List (json.loads)
api_json = '{"product": "Laptop", "specs": ["16GB RAM", "512GB SSD"], "in_stock": true}'
parsed_obj = json.loads(api_json)

print("\nJSON String -> Python Dict:", parsed_obj)
print("Extracted list from JSON:", parsed_obj["specs"])  # Output: ['16GB RAM', '512GB SSD']

# Converting loaded JSON array into a Tuple or Set:
specs_tuple = tuple(parsed_obj["specs"])
specs_set = set(parsed_obj["specs"])
print("JSON array -> Tuple:", specs_tuple)
print("JSON array -> Set:", specs_set)


# ==============================================================================
# 3. Parsing Python-Formatted Strings Safely (ast.literal_eval())
# ==============================================================================
# Sometimes a string contains Python syntax rather than valid JSON — for example:
# - Single quotes instead of double quotes: "{'a': 1, 'b': 2}"
# - Python booleans/None: "{'active': True, 'val': None}"
# - Python tuples or sets: "(1, 2, 3)" or "{10, 20, 30}"
#
# json.loads() will FAIL on these!
# ast.literal_eval() safely parses strings containing Python literals without executing arbitrary code
# (unlike eval(), which is a major security risk).

# Example A: Stringified Dictionary with single quotes & Python True/None
py_dict_str = "{'name': 'Ayesha', 'verified': True, 'notes': None}"
safe_dict = ast.literal_eval(py_dict_str)
print("\nast.literal_eval -> Dict:", safe_dict, "| Type:", type(safe_dict))

# Example B: Stringified Tuple
py_tuple_str = "(100, 200, 300)"
safe_tuple = ast.literal_eval(py_tuple_str)
print("ast.literal_eval -> Tuple:", safe_tuple, "| Type:", type(safe_tuple))

# Example C: Stringified Set
py_set_str = "{'red', 'green', 'blue'}"
safe_set = ast.literal_eval(py_set_str)
print("ast.literal_eval -> Set:", safe_set, "| Type:", type(safe_set))

# Example D: Stringified Nested List
py_list_str = "[['a', 1], ['b', 2]]"
safe_list = ast.literal_eval(py_list_str)
print("ast.literal_eval -> List:", safe_list, "| Type:", type(safe_list))


# ==============================================================================
# 4. Quick Comparison: When to Use Which Tool?
# ==============================================================================
# - str.join() / str.split(): Best for simple delimited text (CSV lines, tags, space-separated words).
# - json.dumps() / json.loads(): Best for standard data interchange (APIs, web apps, cross-language files).
# - ast.literal_eval(): Best for safely parsing string representations of native Python literals
#   (tuples, sets, single-quoted dicts, True/False/None) from logs, text files, or user input.
