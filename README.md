# python_of_agentic_ai_course

This repository of python practice for Agentic AI Course part, here we details with all python start to end of the python coding

# ==============================================================================

# PYTHON VIRTUAL ENVIRONMENT (venv) - COMMANDS & EXAMPLES

# ==============================================================================

# ------------------------------------------------------------------------------

# 1. CREATING A VIRTUAL ENVIRONMENT

# ------------------------------------------------------------------------------

# Syntax:

# python -m venv <name_of_virtual_environment>

# Standard example (creates a folder named 'venv' in the current directory):

python -m venv venv

# Custom name example (creates a folder named 'myenv'):

python -m venv myenv

# Using python3 explicitly (common on macOS and Linux):

python3 -m venv myenv

# Specifying a custom directory path:

python -m venv /path/to/projects/myenv

# Creating with access to global system packages:

python -m venv --system-site-packages myenv

# Creating with a specific Python version (Windows Python Launcher):

py -3.12 -m venv myenv

# ------------------------------------------------------------------------------

# 2. ACTIVATING A VIRTUAL ENVIRONMENT

# ------------------------------------------------------------------------------

# Windows (Command Prompt - cmd.exe):

myenv\Scripts\activate.bat

# Or shorthand:

.\myenv\Scripts\activate

# Windows (PowerShell):

.\myenv\Scripts\Activate.ps1

# Windows (Git Bash):

source myenv/Scripts/activate

# macOS and Linux (bash / zsh):

source myenv/bin/activate

# macOS and Linux (fish shell):

source myenv/bin/activate.fish

# macOS and Linux (csh / tcsh):

source myenv/bin/activate.csh

# ------------------------------------------------------------------------------

# 3. USING THE ACTIVATED ENVIRONMENT (VERIFYING & MANAGING PACKAGES)

# ------------------------------------------------------------------------------

# Verify which Python interpreter is active (should point inside 'myenv'):

# Windows:

where python

# macOS / Linux:

which python

# Check Python version inside the virtual environment:

python --version

# Upgrade pip inside the virtual environment:

python -m pip install --upgrade pip

# Install a single package:

pip install requests

# Install a specific version of a package:

pip install django==5.0.1

# List all installed packages in the current environment:

pip list

# Export installed packages to a requirements.txt file (for reproducibility):

pip freeze > requirements.txt

# Install all packages from an existing requirements.txt file:

pip install -r requirements.txt

# Run a Python script using the virtual environment:

python app.py

# ------------------------------------------------------------------------------

# 4. DEACTIVATING & DELETING A VIRTUAL ENVIRONMENT

# ------------------------------------------------------------------------------

# Deactivate the active virtual environment (works on all OS/shells):

deactivate

# Delete/remove a virtual environment completely (simply delete its folder):

# Windows (Command Prompt):

rmdir /s /q myenv

# Windows (PowerShell):

Remove-Item -Recurse -Force myenv

# macOS / Linux:

rm -rf myenv

################################################################################

# ==============================================================================

# PYTHON VIRTUAL ENVIRONMENTS WITH UV - COMMANDS & ALL POSSIBLE EXAMPLES

# ==============================================================================

# ------------------------------------------------------------------------------

# 1. INSTALLING UV (PREREQUISITE)

# ------------------------------------------------------------------------------

# macOS and Linux:

curl -LsSf https://astral.sh | sh

# Windows (PowerShell):

powershell -ExecutionPolicy ByPass -c "irm https://astral.sh | iex"

# Via pip (any OS):

pip install uv

# ------------------------------------------------------------------------------

# 2. CREATING A VIRTUAL ENVIRONMENT WITH UV

# ------------------------------------------------------------------------------

# Default creation (creates a folder named '.venv' in the current directory):

uv venv

# Custom directory name (e.g., 'myenv'):

uv venv myenv

# Specifying a specific Python version (uv downloads it automatically if missing):

uv venv --python 3.12

# Specifying both a Python version and a custom folder name:

uv venv myenv --python 3.11

# Creating with access to global system packages:

uv venv --system-site-packages

# Creating with a specific seed package (e.g., including standard pip/setuptools):

uv venv --seed

# ------------------------------------------------------------------------------

# 3. ACTIVATING A UV VIRTUAL ENVIRONMENT

# ------------------------------------------------------------------------------

# Windows (Command Prompt - cmd.exe):

.venv\Scripts\activate.bat

# Windows (PowerShell):

.venv\Scripts\Activate.ps1

# Windows (Git Bash):

source .venv/Scripts/activate

# macOS and Linux (bash / zsh):

source .venv/bin/activate

# macOS and Linux (fish shell):

source .venv/bin/activate.fish

# macOS and Linux (csh / tcsh):

source .venv/bin/activate.csh

# ------------------------------------------------------------------------------

# 4. MANAGING PACKAGES IN THE ENVIRONMENT (UV PIP INTERFACE)

# ------------------------------------------------------------------------------

# Note: 'uv pip' automatically detects '.venv' even without activating it!

# Install a single package:

uv pip install requests

# Install multiple packages at once:

uv pip install numpy pandas matplotlib

# Install a specific package version:

uv pip install fastapi==0.115.0

# Install packages from a requirements.txt file:

uv pip install -r requirements.txt

# Install into a specific non-default virtual environment without activating:

uv pip install --python myenv requests

# List installed packages in the virtual environment:

uv pip list

# Export installed packages to requirements.txt:

uv pip freeze > requirements.txt

# Uninstall a package:

uv pip uninstall requests

# ------------------------------------------------------------------------------

# 5. RUNNING SCRIPTS WITHOUT MANUAL ACTIVATION (UV RUN)

# ------------------------------------------------------------------------------

# Run a Python script using the local '.venv' automatically:

uv run app.py

# Run a script with temporary dependencies (creates an isolated cached env):

uv run --with requests script.py

# Run a script using a specific Python version:

uv run --python 3.12 app.py

# ------------------------------------------------------------------------------

# 6. MODERN UV PROJECT WORKFLOW (AUTOMATIC VENV + LOCKFILE)

# ------------------------------------------------------------------------------

# Initialize a new project (creates pyproject.toml):

uv init my-project
cd my-project

# Add a dependency (automatically creates '.venv', installs package, updates uv.lock):

uv add requests

# Add a development-only dependency:

uv add --dev pytest

# Remove a dependency:

uv remove requests

# Sync environment exactly with uv.lock (ideal for team reproducibility):

uv sync

# Run project code inside the managed environment:

uv run python main.py

# ------------------------------------------------------------------------------

# 7. DEACTIVATING & DELETING A UV VIRTUAL ENVIRONMENT

# ------------------------------------------------------------------------------

# Deactivate (if manually activated):

deactivate

# Delete/remove the virtual environment folder:

# Windows (Command Prompt):

rmdir /s /q .venv

# Windows (PowerShell):

Remove-Item -Recurse -Force .venv

# macOS / Linux:

rm -rf .venv
