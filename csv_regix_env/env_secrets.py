# ==============================================================================
# File 4: Environment Variables & API Secrets (env_secrets.py)
# ==============================================================================
# Rule #1 of API & AI Development:
# NEVER hardcode API keys, database passwords, or secret tokens directly in .py files!
# Instead, store secrets in a local '.env' file (which is added to '.gitignore')
# and load them into environment variables at runtime.

import os


# ==============================================================================
# 1. Reading & Setting Environment Variables with Built-in 'os' Module
# ==============================================================================

# Setting a temporary environment variable for the current process
os.environ["APP_MODE"] = "development"

# Method A: os.getenv("KEY", default_value) -> Recommended (returns None or default if missing)
app_mode = os.getenv("APP_MODE", "production")
missing_key = os.getenv("NON_EXISTENT_KEY", "default_fallback")

print("APP_MODE:", app_mode)
print("NON_EXISTENT_KEY:", missing_key)

# Method B: os.environ["KEY"] -> Raises KeyError if the variable does not exist
try:
  secret = os.environ["REQUIRED_API_KEY"]
except KeyError as e:
  print(f"Caught KeyError: Missing required environment variable {e}")


# ==============================================================================
# 2. Helper Function to Enforce Required API Keys Safely
# ==============================================================================
def get_required_env(var_name: str) -> str:
  value = os.getenv(var_name)
  if not value:
    raise EnvironmentError(
      f"Missing required environment variable '{var_name}'. "
      f"Please set it in your .env file or system environment."
    )
  return value

# Safe preview helper (masks secret keys when logging)
def mask_secret(secret_value: str, visible_chars: int = 4) -> str:
  if len(secret_value) <= visible_chars:
    return "*" * len(secret_value)
  return "*" * (len(secret_value) - visible_chars) + secret_value[-visible_chars:]

sample_key = "sk-proj-9876543210abcdef"
print("\nMasked API key for safe logging:", mask_secret(sample_key))


# ==============================================================================
# 3. Loading a '.env' File (Manual Parser Demo + python-dotenv)
# ==============================================================================
# Standard .env file format:
#   OPENAI_API_KEY=sk-your-secret-key-here
#   DATABASE_URL=mssql+pyodbc://localhost/mydb
#   DEBUG=True
#
# In real projects, install python-dotenv:
#   uv add python-dotenv   (or: pip install python-dotenv)
#
# And load variables at the top of your script with two lines:
#   from dotenv import load_dotenv
#   load_dotenv()  # Reads .env file and loads values into os.environ

# Runnable demonstration creating and reading a temporary .env file:
demo_env_path = ".env.demo"
with open(demo_env_path, "w") as f:
  f.write("MODEL_NAME=gpt-4o-mini\n")
  f.write("DEMO_API_KEY=sk-demo-12345xyz\n")

# Simple loader (mimics what python-dotenv's load_dotenv() does):
with open(demo_env_path, "r") as f:
  for line in f:
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
      key, val = line.split("=", 1)
      os.environ[key] = val

loaded_model = get_required_env("MODEL_NAME")
loaded_key = get_required_env("DEMO_API_KEY")

print("\nLoaded MODEL_NAME:", loaded_model)
print("Loaded DEMO_API_KEY (masked):", mask_secret(loaded_key))

# Clean up temporary demo file
if os.path.exists(demo_env_path):
  os.remove(demo_env_path)


# ==============================================================================
# 4. .gitignore Checklist for Secrets
# ==============================================================================
# Always ensure your .gitignore file includes:
#   .env
#   .env.*
#   !.env.example
#
# Tip: Commit a '.env.example' file with placeholder keys (e.g., OPENAI_API_KEY=your_key_here)
# so teammates know which environment variables are required without exposing real secrets.
