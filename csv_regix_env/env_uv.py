# ==============================================================================
# File 1: Virtual Environments & uv Package Manager (env_uv.py)
# ==============================================================================
# Why Virtual Environments Matter:
# When you run 'pip install <package>' globally without an active virtual environment,
# packages install into your system/user site-packages directory. This can cause
# version conflicts between different projects.
#
# Virtual environments create an isolated Python folder per project so each project
# keeps its own independent dependencies.


# ==============================================================================
# PART 1: Standard Python venv + pip Commands (Run in PowerShell Terminal)
# ==============================================================================
# Step 1: Create a virtual environment named '.venv'
#   python -m venv .venv
#
# Step 2: Activate the virtual environment in Windows PowerShell
#   .\.venv\Scripts\Activate.ps1
#   (Note: If PowerShell blocks script execution, run once:
#    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser)
#
# Step 3: Install packages inside the active virtual environment
#   pip install pyodbc
#
# Step 4: Export installed packages to requirements.txt
#   pip freeze > requirements.txt
#
# Step 5: Reinstall packages from requirements.txt on another machine
#   pip install -r requirements.txt
#
# Step 6: Deactivate the virtual environment when finished
#   deactivate


# ==============================================================================
# PART 2: Modern 'uv' Workflow (Fast Rust-Based Replacement for pip + venv)
# ==============================================================================
# Installing uv (if not already installed):
#   pip install uv
#
# Step 1: Initialize a new Python project (creates pyproject.toml, .python-version, main.py)
#   uv init
#
# Step 2: Create a virtual environment (.venv)
#   uv venv
#
# Step 3: Activate the virtual environment in Windows PowerShell
#   .\.venv\Scripts\Activate.ps1
#
# Step 4: Add a package (installs it AND automatically updates pyproject.toml & uv.lock)
#   uv add pyodbc python-dotenv pydantic
#
# Step 5: Add a development-only dependency (like pytest)
#   uv add --dev pytest
#
# Step 6: Remove a package
#   uv remove pyodbc
#
# Step 7: Run any Python file inside the uv environment (even without manually activating!)
#   uv run env_uv.py
#
# Step 8: Sync/recreate the exact environment from uv.lock
#   uv sync


# ==============================================================================
# PART 3: Runnable Python Code to Inspect Your Current Environment
# ==============================================================================
import sys
import os
from importlib import metadata

# Check whether this script is currently running inside a virtual environment
is_venv = sys.prefix != sys.base_prefix

print("Python Version:", sys.version.split())
print("Active Python Executable:", sys.executable)
print("Base Python Prefix:", sys.base_prefix)
print("Current Prefix:", sys.prefix)
print("Running inside a Virtual Environment?:", is_venv)

# List installed packages in the active environment
installed = sorted(
  [f"{dist.metadata['Name']}=={dist.version}" for dist in metadata.distributions()],
  key=str.lower
)
print(f"\nTotal installed packages: {len(installed)}")
for pkg in installed[:8]:
  print(" -", pkg)
