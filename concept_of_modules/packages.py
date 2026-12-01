# <!-- Python notes formatting | Python packages, __init__.py, subpackages, and relative imports with code examples -->
# Python Packages
"""
# In Python, packages are a way to organize related modules into a directory hierarchy.
# Packages allow for modular code organization, making projects 
# more readable, reusable, and maintainable.
# A package is essentially a directory that contains a special __init__.py 
# file and one or more modules (Python files).
#
# Packages are particularly useful for:
# - Grouping related functionality.
# - Avoiding module name conflicts in larger codebases.
# - Providing a clear project structure.


# ==============================================================================
# 1. Syntax & Package Directory Structure
# ==============================================================================
# The structure of a Python package typically looks like this:
#
# project_name/
#     package_name/
#         __init__.py       # Marks the directory as a package (can be empty or include initialization code)
#         module1.py        # First module in the package
#         module2.py        # Second module in the package
#     main.py               # Main program
#
# The __init__.py file is required to make Python treat the directory as a regular package.
# Modules (.py files) inside the package can be imported and used in other parts of the project.


# ==============================================================================
# 2. Importing a Package (Syntax Overview)
# ==============================================================================
# To use a package or its modules, the syntax is:
#
# import package_name.module_name
#
# # OR
# from package_name import module_name
#
# # OR (import specific functions or classes)
# from package_name.module_name import function_name, class_name


# ==============================================================================
# 3. Core Example: Creating and Using a Python Package (Runnable Demo)
# ==============================================================================
# Directory layout being created below:
# mypackage/
#     __init__.py
#     module1.py
#     module2.py
"""

import os
import shutil

os.makedirs("mypackage", exist_ok=True)

# __init__.py: Indicates that the directory mypackage is a package.
# It can be empty or contain initialization code / public exports for the package.
with open("mypackage/__init__.py", "w") as f:
  f.write(
    "PACKAGE_VERSION = '1.0.0'\n"
    "from .module1 import greet\n"
    "from .module2 import farewell\n"
    "__all__ = ['greet', 'farewell', 'module1', 'module2']\n"
  )

# module1.py: A module within the package that contains functions or classes.
with open("mypackage/module1.py", "w") as f:
  f.write(
    "def greet(name):\n"
    "  return f'Hello, {name}!'\n"
  )

# module2.py: Another module within the package.
with open("mypackage/module2.py", "w") as f:
  f.write(
    "def farewell(name):\n"
    "  return f'Goodbye, {name}!'\n"
  )

# Using the Package (like in test_package.py):
import mypackage.module1 as m1
import mypackage.module2 as m2

print(m1.greet("Alice"))     # Output: Hello, Alice!
print(m2.farewell("Alice"))  # Output: Goodbye, Alice!


# ==============================================================================
# 4. More Possible Examples of Working with Python Packages
# ==============================================================================

# Example A: Importing Directly from the Package Root (via __init__.py re-exports)
# Because __init__.py imported 'greet' and 'farewell', users don't need to know the internal module names:
import mypackage
from mypackage import greet, farewell

print("\nPackage version from __init__.py:", mypackage.PACKAGE_VERSION)
print("Direct import from package:", greet("Bob"))
print("Direct import from package:", farewell("Bob"))


# Example B: Nested Subpackages & Intra-Package Relative Imports
# Packages can contain nested subpackages (directories with their own __init__.py):
#
# shop_pkg/
#     __init__.py
#     pricing/
#         __init__.py
#         tax.py
#         discount.py
#     orders/
#         __init__.py
#         checkout.py      # Uses relative imports: from ..pricing.tax import add_tax

os.makedirs("shop_pkg/pricing", exist_ok=True)
os.makedirs("shop_pkg/orders", exist_ok=True)

with open("shop_pkg/__init__.py", "w") as f:
  f.write("")

with open("shop_pkg/pricing/__init__.py", "w") as f:
  f.write("")

with open("shop_pkg/pricing/tax.py", "w") as f:
  f.write(
    "def add_tax(amount, rate=0.10):\n"
    "  return amount * (1 + rate)\n"
  )

with open("shop_pkg/pricing/discount.py", "w") as f:
  f.write(
    "def apply_discount(amount, discount_pct):\n"
    "  return amount * (1 - discount_pct)\n"
  )

with open("shop_pkg/orders/__init__.py", "w") as f:
  f.write("")

# Using relative imports (.. moves up one package level to shop_pkg):
with open("shop_pkg/orders/checkout.py", "w") as f:
  f.write(
    "from ..pricing.tax import add_tax\n"
    "from ..pricing.discount import apply_discount\n\n"
    "def calculate_total(price, discount_pct=0.0):\n"
    "  discounted = apply_discount(price, discount_pct)\n"
    "  return round(add_tax(discounted), 2)\n"
  )

import importlib

checkout = importlib.import_module("shop_pkg.orders.checkout")
calculate_total = checkout.calculate_total
print("\nSubpackage checkout total:", calculate_total(100, discount_pct=0.20))  # Output: 88.0


# Example C: Inspecting Package Metadata (__package__, __path__, __all__)
print("\nPackage name (__name__):", mypackage.__name__)
print("Package path (__path__):", list(mypackage.__path__))
print("Module's parent package (__package__):", m1.__package__)
print("Public exports (__all__):", mypackage.__all__)


# Example D: Popular Built-in & Third-Party Packages Structure
# Standard library packages:
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

parsed_url = urlparse("https://example.com")
print("\nStandard package (urllib.parse) host:", parsed_url.netloc)

# Third-party package installation commands (run in terminal, not Python):
# pip install requests
# pip install numpy pandas
# pip list


# Clean up temporary demo package folders
for pkg_dir in ["mypackage", "shop_pkg"]:
  if os.path.exists(pkg_dir):
    shutil.rmtree(pkg_dir)
