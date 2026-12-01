# <!-- Python notes formatting | Python modules, imports, standard and third-party modules with code examples -->
# Python Modules
"""
# A module is a Python file that contains functions, definitions, and statements that can be included
# in other files within an application. Technically, all files with the .py format are modules.
#
# Conceptually, modules are named units of code that can be reused across applications and allow us
# to access shared libraries (collections of modules) and packages (modules with nested modules 
# and packages).
# Instead of entering commands directly into a Python interpreter, code can be saved as a module
# for later use in other applications.


# ==============================================================================
# 1. Creating and Importing Modules
# ==============================================================================
# A module can be created by saving a Python file with the .py file extension.
# It can then be imported into another .py file with an import statement.
#
# For example, a separate video_player.py file that was previously saved can be imported in other files:
# import video_player
# # Rest of the program starts here...
#
# The program now has access to all functions, objects, and 
# statements contained within the video_player module.

"""
# Example: Creating a module dynamically and importing it (runnable demonstration)
import os
import sys



with open("video_player.py", "w") as mod_file:
  mod_file.write(
    "DEFAULT_VOLUME = 50\n"
    "def play(title):\n"
    "  return f'Playing: {title}'\n"
    "class VideoPlayer:\n"
    "  def __init__(self, resolution='1080p'):\n"
    "    self.resolution = resolution\n"
  )

import video_player
print("Module variable:", video_player.DEFAULT_VOLUME)
print("Module function:", video_player.play("Python Tutorial"))


# ==============================================================================
# 2. Importing Specific Resources
# ==============================================================================
# Instead of importing the whole module, individually named resources can be specified. For example:
from video_player import VideoPlayer

# This will import only the VideoPlayer class from a given video_player module,
# rather than all types of collections contained within it.
# It’s often useful to import only what is needed to avoid slowing the program down
# and polluting the local namespace where the code runs.

player = VideoPlayer("4K")
print("Imported class instance:", player.resolution)

# Importing multiple specific items at once:
from math import pi, sqrt, factorial
print("Multiple imports:", round(pi, 2), sqrt(16), factorial(4))


# ==============================================================================
# 3. Namespaces, Scope, and Aliasing (the 'as' keyword)
# ==============================================================================
# A module within our local namespace can be renamed by creating an alias using the 'as' keyword. For example:
# from bs4 import BeautifulSoup as bs
#
# Aliasing is especially convenient for shortening module names and managing the local namespace
# where our code executes (and avoiding naming collisions).
# Once a module is imported, it is within the scope of the program and it can be accessed in the local namespace.

import datetime as dt
from video_player import play as start_video

print("Aliased module (dt):", dt.date.today())
print("Aliased function:", start_video("Intro to Modules"))

# Inspecting module attributes and search paths:
print("Module name:", video_player.__name__)
print("Module file:", video_player.__file__)
print("Available attributes in video_player:", [attr for attr in dir(video_player) if not attr.startswith("__")])


# ==============================================================================
# 4. Python Standard Modules (Built-in Standard Library Examples)
# ==============================================================================
# Python comes with several different built-in modules that provide a variety of functions. They include:

# A. collections: Provides additional specialized container datatypes (Counter, deque, defaultdict, namedtuple).
from collections import Counter, namedtuple

word_counts = Counter(["apple", "banana", "apple", "cherry", "banana", "apple"])
print("\ncollections.Counter:", word_counts)

Point = namedtuple("Point", ["x", "y"])
pt = Point(10, 20)
print("collections.namedtuple:", pt.x, pt.y)


# B. functools: Provides higher-order functions and operations on callable objects (lru_cache, partial, reduce).
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
  if n < 2:
    return n
  return fib(n - 1) + fib(n - 2)

print("functools.lru_cache fib(10):", fib(10))


# C. glob: Allows matching file paths per Unix shell rules (wildcards like *, ?, []).
import glob

py_files = glob.glob("*.py")
print("glob.glob('*.py'):", py_files)


# D. json: Provides functions for encoding and decoding JSON objects.
import json

json_str = json.dumps({"module": "json", "standard": True})
print("json.dumps:", json_str)


# E. math: Provides useful mathematical functions and constants.
import math

print("math.ceil(4.1) & math.pi:", math.ceil(4.1), round(math.pi, 4))


# F. random: Provides functions for generating pseudo-random numbers and selections.
import random

print("random.randint(1, 100):", random.randint(1, 100))
print("random.choice:", random.choice(["red", "green", "blue"]))


# G. time: Provides various time-related functions (timestamps, delays, performance counters).
import time

start_time = time.perf_counter()
time.sleep(0.01)
elapsed = time.perf_counter() - start_time
print(f"time.perf_counter elapsed: {elapsed:.4f}s")


# ==============================================================================
# 5. Python Third-Party Modules (Installed via pip)
# ==============================================================================
# Python has a very broad selection of third-party modules that are devoted to particular tasks.
# These are typically installed from PyPI using: pip install <package_name>
#
# Popular Third-Party Modules:
# - NumPy: A popular open-source Python library used for complex mathematical operations and multi-dimensional arrays.
# - Pandas: A popular open-source Python module used for data analysis and manipulation (DataFrames).
# - PySpark: A Python API for Apache Spark, consisting of several modules for distributed big-data processing.
# - PyTorch: An open-source framework that offers an optimized tensor library for deep learning.
# - tqdm: A module that allows the generation of progress bars in Python loops.

# Example usage patterns for third-party modules (commented out in case not installed locally):

# --- NumPy Example (pip install numpy) ---
# import numpy as np
# arr = np.array([1, 2, 3, 4])
# print(arr * 2)  # Output: [2 4 6 8]

# --- Pandas Example (pip install pandas) ---
# import pandas as pd
# df = pd.DataFrame({"Name": ["Ali", "Sara"], "Score": [90, 95]})
# print(df)

# --- tqdm Example (pip install tqdm) ---
# from tqdm import tqdm
# for i in tqdm(range(100), desc="Processing"):
#   pass

# --- PyTorch Example (pip install torch) ---
# import torch
# tensor = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
# print(tensor.shape)

# --- PySpark Example (pip install pyspark) ---
# from pyspark.sql import SparkSession
# spark = SparkSession.builder.appName("DemoApp").getOrCreate()


# ==============================================================================
# 6. Packages & __init__.py Structure (Concept Example)
# ==============================================================================
# A package is a folder containing multiple Python modules and an __init__.py file:
#
# my_package/
# ├── __init__.py
# ├── audio.py
# └── video.py
#
# Importing from a package:
# from my_package import video
# from my_package.audio import set_volume

# Clean up temporary demo module created above
if os.path.exists("video_player.py"):
  os.remove("video_player.py")
