# <!-- Python notes formatting | CSV (csv module) and URL query-string (urllib.parse) conversions with lists and dicts -->
# ==============================================================================
# CSV (csv module) & Query-String (urllib.parse) Conversions with Lists & Dicts
# ==============================================================================
# Python's built-in 'csv' and 'urllib.parse' modules make it straightforward to
# convert lists and dictionaries to and from tabular CSV data and URL query strings.

import csv
import io
import os
from urllib.parse import urlencode, parse_qs, parse_qsl, urlparse, urlunparse


# ==============================================================================
# PART 1: CSV Conversions (Using Python's 'csv' Module)
# ==============================================================================
# Note: Always open CSV files with newline="" to prevent blank lines on Windows.
# - csv.writer / csv.reader: Converts between LISTS of values and CSV rows.
# - csv.DictWriter / csv.DictReader: Converts between DICTIONARIES and CSV rows (using headers as keys).


# ------------------------------------------------------------------------------
# 1A. List of Lists <-> CSV File (csv.writer & csv.reader)
# ------------------------------------------------------------------------------
rows_as_lists = [
  ["id", "name", "department", "salary"],
  [101, "Ali", "Engineering", 95000],
  [102, "Sara", "Design", 82000],
  [103, "Zain", "Marketing", 76000]
]

# Writing a List of Lists -> CSV file
with open("employees_list.csv", "w", newline="") as f:
  writer = csv.writer(f)
  writer.writerows(rows_as_lists)

# Reading CSV file -> List of Lists
with open("employees_list.csv", "r", newline="") as f:
  reader = csv.reader(f)
  loaded_lists = list(reader)

print("CSV -> List of Lists:")
for row in loaded_lists:
  print(" ", row)
# Note: All values read from CSV are strings by default (e.g., '101', '95000').


# ------------------------------------------------------------------------------
# 1B. List of Dictionaries <-> CSV File (csv.DictWriter & csv.DictReader)
# ------------------------------------------------------------------------------
employees_as_dicts = [
  {"id": 101, "name": "Ali", "role": "Backend Dev"},
  {"id": 102, "name": "Sara", "role": "UI/UX Designer"},
  {"id": 103, "name": "Zain", "role": "Data Analyst"}
]

fieldnames = ["id", "name", "role"]

# Writing a List of Dictionaries -> CSV file
with open("employees_dict.csv", "w", newline="") as f:
  dict_writer = csv.DictWriter(f, fieldnames=fieldnames)
  dict_writer.writeheader()               # Writes column names from fieldnames
  dict_writer.writerows(employees_as_dicts)

# Reading CSV file -> List of Dictionaries
with open("employees_dict.csv", "r", newline="") as f:
  dict_reader = csv.DictReader(f)
  loaded_dicts = [dict(row) for row in dict_reader]

print("\nCSV -> List of Dictionaries:")
for emp in loaded_dicts:
  print(" ", emp)


# ------------------------------------------------------------------------------
# 1C. In-Memory CSV String <-> List / Dict (Using io.StringIO)
# ------------------------------------------------------------------------------
# Useful when working with CSV strings from APIs or databases without creating files on disk.
raw_csv_text = "product,price,in_stock\nLaptop,1200,True\nMouse,25,False"

csv_buffer = io.StringIO(raw_csv_text)
in_memory_dicts = list(csv.DictReader(csv_buffer))
print("\nIn-Memory CSV String -> Dicts:", in_memory_dicts)

# Converting Dicts back into an in-memory CSV string:
output_buffer = io.StringIO()
writer = csv.DictWriter(output_buffer, fieldnames=["product", "price", "in_stock"])
writer.writeheader()
writer.writerows(in_memory_dicts)
print("Dicts -> In-Memory CSV String:\n" + output_buffer.getvalue().strip())


# ==============================================================================
# PART 2: URL Query-String Conversions (Using 'urllib.parse')
# ==============================================================================
# Query strings appear after '?' in URLs (e.g., "search=python+notes&page=2&tag=lists&tag=dicts").


# ------------------------------------------------------------------------------
# 2A. Dictionary / List of Tuples -> URL Query String (urlencode)
# ------------------------------------------------------------------------------
params_dict = {
  "query": "python programming",
  "page": 1,
  "sort": "newest"
}

# Basic Dict -> Query String
query_str = urlencode(params_dict)
print("\nDict -> Query String:", query_str)
# Output: query=python+programming&page=1&sort=newest

# Handling repeated keys (lists as dictionary values) with doseq=True:
multi_params = {
  "category": "books",
  "tag": ["python", "coding", "beginner"]
}

# Without doseq=True, the list is stringified literally; WITH doseq=True, each item gets its own key:
multi_query_str = urlencode(multi_params, doseq=True)
print("Multi-value Dict -> Query String (doseq=True):", multi_query_str)
# Output: category=books&tag=python&tag=coding&tag=beginner

# List of (key, value) Tuples -> Query String (preserves exact key order & duplicates):
tuple_params = [("filter", "active"), ("filter", "verified"), ("limit", 10)]
print("List of Tuples -> Query String:", urlencode(tuple_params))
# Output: filter=active&filter=verified&limit=10


# ------------------------------------------------------------------------------
# 2B. URL Query String -> Dictionary or List of Tuples (parse_qs & parse_qsl)
# ------------------------------------------------------------------------------
sample_query = "category=books&tag=python&tag=coding&page=2"

# 1. parse_qs(): Query String -> Dictionary where EVERY value is a LIST of strings
parsed_dict_lists = parse_qs(sample_query)
print("\nQuery String -> Dict of Lists (parse_qs):", parsed_dict_lists)
# Output: {'category': ['books'], 'tag': ['python', 'coding'], 'page': ['2']}

# Flattening single-value lists into a clean 1-to-1 Dictionary:
flat_dict = {k: v if len(v) == 1 else v for k, v in parsed_dict_lists.items()}
print("Flattened Dict:", flat_dict)
# Output: {'category': 'books', 'tag': ['python', 'coding'], 'page': '2'}

# 2. parse_qsl(): Query String -> List of (key, value) Tuples
parsed_pairs = parse_qsl(sample_query)
print("Query String -> List of Tuples (parse_qsl):", parsed_pairs)
# Output: [('category', 'books'), ('tag', 'python'), ('tag', 'coding'), ('page', '2')]


# ------------------------------------------------------------------------------
# 2C. Full End-to-End URL Parsing & Building (urlparse + parse_qs + urlunparse)
# ------------------------------------------------------------------------------
full_url = "https://example.com"

# Step 1: Parse the full URL into components
parsed_url = urlparse(full_url)
current_params = parse_qs(parsed_url.query)
print("\nExtracted query params from URL:", current_params)

# Step 2: Update query parameters (e.g., increment page and add a filter)
current_params["page"] = ["2"]
current_params["format"] = ["json"]

# Step 3: Rebuild the updated URL cleanly
new_query = urlencode(current_params, doseq=True)
updated_url = urlunparse(parsed_url._replace(query=new_query))
print("Rebuilt URL:", updated_url)
# Output: https://example.com


# Clean up generated demo CSV files
for csv_file in ["employees_list.csv", "employees_dict.csv"]:
  if os.path.exists(csv_file):
    os.remove(csv_file)
