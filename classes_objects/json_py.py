# Python JSON Module

# <!-- Python notes formatting | Python json module, dump, load, dumps, loads with examples -->
# JSON Module in Python
# The json module provides tools for working with the JavaScript Object Notation (JSON) format.
# It can be imported with the following line:

import json
import os

"""
JSON in Python is based on the object-literal syntax of JavaScript.
The following Python data types can be converted to JSON strings in Python:
- Booleans (bool type -> true / false)
- Dictionaries (dict type -> JSON object {})
- Number types (i.e., int and float -> JSON number)
- Sequence types (i.e., lists and tuples -> JSON array [])
- Strings (str type -> JSON string "")
- NoneType (None -> null)

The following functions are provided by the json module:
- json.dump(): Encodes (serializes) a Python object and writes it directly to a JSON file.
- json.load(): Parses (deserializes) JSON data from a file-like object and converts it into a Python object.
- json.dumps(): Encodes a Python object into a JSON-formatted string (in memory).
- json.loads(): Parses a JSON-formatted string into a Python object (in memory).
"""


# ==============================================================================
# 1. Working with JSON Files: json.dump() and json.load()
# ==============================================================================

# Sample Python dictionary containing all JSON-supported data types
user_profile = {
  "id": 101,
  "username": "ali_khan",
  "is_active": True,
  "rating": 4.85,
  "skills": ["Python", "SQL", "Git"],
  "coordinates": (33.6844, 73.0479),
  "middle_name": None
}

# Example A: Writing a Python object to a JSON file using json.dump()
with open("user_profile.json", "w") as json_file:
  json.dump(user_profile, json_file, indent=2)

# Example B: Reading JSON data from a file into a Python dictionary using json.load()
with open("user_profile.json", "r") as json_file:
  loaded_profile = json.load(json_file)

print("Loaded from file:", loaded_profile)
print("Username:", loaded_profile["username"])
print("Note tuple became a list:", type(loaded_profile["coordinates"]))  # Output: <class 'list'>


# ==============================================================================
# 2. Working with JSON Strings: json.dumps() and json.loads()
# ==============================================================================

# Example A: Converting a Python object to a JSON string using json.dumps()
json_string = json.dumps(user_profile)
print("\nCompact JSON string:")
print(json_string)

# Example B: Pretty-printing & sorting keys with json.dumps()
pretty_json = json.dumps(user_profile, indent=4, sort_keys=True)
print("\nPretty-printed & sorted JSON string:")
print(pretty_json)

# Example C: Parsing a JSON string into a Python dictionary using json.loads()
raw_api_response = '{"status": 200, "success": true, "items": ["book", "pen"], "discount": null}'
parsed_data = json.loads(raw_api_response)

print("\nParsed Python dictionary:", parsed_data)
print("Status code:", parsed_data["status"])        # Output: 200
print("Success flag:", parsed_data["success"])      # Output: True
print("Discount value:", parsed_data["discount"])   # Output: None


# ==============================================================================
# 3. More Practical JSON Examples
# ==============================================================================

# Example A: Updating an Existing JSON File (Read -> Modify -> Write)
with open("user_profile.json", "r") as file:
  data = json.load(file)

data["skills"].append("Docker")
data["is_active"] = False

with open("user_profile.json", "w") as file:
  json.dump(data, file, indent=2)

with open("user_profile.json", "r") as file:
  print("\nUpdated JSON file contents:")
  print(file.read())


# Example B: Handling Invalid JSON Strings with json.JSONDecodeError
malformed_json = '{"name": "Sara", "age": 25,}'  # Trailing comma is invalid in JSON
try:
  json.loads(malformed_json)
except json.JSONDecodeError as e:
  print(f"\nCaught JSONDecodeError: {e.msg} at line {e.lineno}, column {e.colno}")


# Example C: Custom Serialization for Unsupported Types (e.g., sets or custom objects)
# Sets are not JSON-serializable by default, so we can pass a 'default' handler function.
def custom_serializer(obj):
  if isinstance(obj, set):
    return list(obj)
  raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")

tags_data = {"article": "Python JSON", "tags": {"python", "json", "data"}}
serialized_tags = json.dumps(tags_data, default=custom_serializer)
print("\nSerialized with custom handler:", serialized_tags)


# Clean up generated demo JSON file
if os.path.exists("user_profile.json"):
  os.remove("user_profile.json")

