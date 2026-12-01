# Python pip

"""
# pip is the package installer used in Python to install code packages. A similar tool is
# Node Package Manager (npm) in JavaScript. Much like npm, pip is the same community-driven
# package space, but for Python.
#
# Packages:
# The concept of packages is not unique to pip. A package is a collection of code that is
# designed for a specific purpose. These packages are also meant to be re-used and
# distributed by other developers.
# One example is Flask. Much like how Express can facilitate the creation of server routes
# for backend development in JavaScript, Flask can offer the same reproducible and concise
# solution for developers who use Python.
#
# Python Package Index Repository (PyPI):
# The Python Package Index Repository (PyPI) hosts a large collection of packages. The
# official package installer of PyPI is pip, which is used in the command line. A good
# practice to understand how to use a package is reading its documentation on PyPI.
#
# Documentation on PyPI typically comes with the following:
# - A list of requirements to run the package.
# - Instructions for installing the package.
# - One or more examples of how the package is implemented.
#
# pip Installation:
# pip commonly comes with the installation of Python. Therefore, the first step in
# installing pip is verifying that it is already installed. This step can vary between
# versions of Python as well as what machine it is running on. The examples below are for
# version 3.6.3 and above.
"""

import subprocess
import sys

# Check the active Python version
print("Python version:", sys.version)

# Run: py -m pip --version (or python -m pip --version on Linux/macOS)
pip_check = subprocess.run(
    [sys.executable, "-m", "pip", "--version"], capture_output=True, text=True
)
print("Pip version:", pip_check.stdout.strip())



"""
# Note: As per the pip documentation, pip maintainers no longer support Python 2 and below.
# Python 3.4 and above have pip installed by default.
#
# To upgrade pip in the terminal:
# Windows:     py -m pip install --upgrade pip
# Linux/macOS: python -m pip install --upgrade pip
#
# Installing packages from PyPI:
# In the terminal, you can install a real package (like requests or flask) instead of a
# placeholder like ACoolPackage:
# py -m pip install requests
"""


# Suitable Example: Using an installed third-party package (e.g., 'requests')
try:
    import requests

    response = requests.get("https://github.com", timeout=5)
    print("Successfully imported 'requests'! GitHub API Status:", response.status_code)
except ImportError:
    print(
        "'requests' is not installed yet. Run 'pip install requests' in your terminal."
    )


"""


# Virtual Environments with pip:
# Managing dependencies effectively is crucial when working on multiple Python projects.
# Without isolation, different projects might require different versions of the same
# package, which can lead to conflicts. Virtual environments create isolated environments
# for each project so dependencies do not interfere with one another.
#
# Step 1: Create a virtual environment (run in terminal)
# python -m venv venv_name
#
# Step 2: Activate the virtual environment (run in terminal)
# Windows:     venv_name\Scripts\activate
# Linux/macOS: source venv_name/bin/activate
#
# Step 3: Install dependencies inside the active virtual environment
# pip install -r requirements.txt
#
# Step 4: Deactivate the virtual environment when done
# deactivate

"""


# Suitable Example: Check if the script is currently running inside a virtual environment
in_venv = sys.prefix != sys.base_prefix
print("Running inside a virtual environment?:", in_venv)
print("Current environment path:", sys.prefix)


# Generating a requirements.txt File:
# To help others reproduce the environment, generate a requirements.txt file listing all
# installed packages and their versions (run in terminal):
# pip freeze > requirements.txt
#
# Others can recreate the exact environment by running:
# pip install -r requirements.txt

# Suitable Example: Programmatically preview installed packages (similar to 'pip freeze')
installed = subprocess.run(
    [sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True
)
packages_list = installed.stdout.strip().splitlines()
print(f"Total packages installed in this environment: {len(packages_list)}")
if packages_list:
    print("Sample installed packages:", packages_list[:5])
