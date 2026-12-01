# <!-- Python notes formatting | functools.partial, functools.wraps, and closures with nonlocal keyword -->
# Advanced Higher-Order Functions & Stateful Closures in Python

# ==============================================================================
# PART 1: functools.partial (Partial Function Application)
# ==============================================================================
# functools.partial is a higher-order function that "freezes" (pre-fills) one or more
# arguments of an existing function and returns a new, simplified callable function.
# Syntax: new_func = partial(original_func, arg1, arg2, kwarg1=val1, ...)

from functools import partial, wraps


# Example 1: Pre-filling Positional Arguments
def power(base, exponent):
  return base ** exponent

# Create specialized functions by fixing the 'exponent' argument
square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print("Square of 5:", square(5))  # Output: 25
print("Cube of 5:", cube(5))      # Output: 125


# Example 2: Pre-filling Keyword Arguments (Configuration / Formatting)
def send_email(recipient, subject, body, sender="noreply@system.com", priority="Normal"):
  print(f"From: {sender} | To: {recipient} | Priority: {priority}")
  print(f"Subject: {subject} -> {body}\n")

# Create a specialized urgent alert function with pre-set sender and priority
send_urgent_alert = partial(
  send_email,
  sender="alerts@system.com",
  priority="HIGH"
)

send_urgent_alert("admin@example.com", "Server Down", "CPU usage hit 99%.")


# Example 3: Combining partial() with map() or filter()
def multiply(x, y):
  return x * y

numbers = [1, 2, 3, 4, 5]
# Fix x=10 so the function only takes one argument (y) for map()
times_ten = partial(multiply, 10)
print("Mapped with partial:", list(map(times_ten, numbers)))  # Output: [10, 20, 30, 40, 50]


# Example 4: Simplifying Built-in Functions (e.g., int() base conversion)
base_2_to_int = partial(int, base=2)
base_16_to_int = partial(int, base=16)

print("Binary '1010' to int:", base_2_to_int("1010"))  # Output: 10
print("Hex '1F' to int:", base_16_to_int("1F"))        # Output: 31


# ==============================================================================
# PART 2: functools.wraps (Preserving Metadata in Decorators)
# ==============================================================================
# When writing decorators (higher-order functions that wrap another function),
# the wrapper function normally overwrites the original function's metadata
# (such as __name__, __doc__, and __annotations__).
# @wraps(func) copies the original function's metadata onto the wrapper function.


# Example 1: WITHOUT @wraps (Metadata is lost!)
def bad_logger(func):
  def wrapper(*args, **kwargs):
    """Wrapper docstring"""
    print(f"Running {func.__name__}...")
    return func(*args, **kwargs)
  return wrapper

@bad_logger
def calculate_tax(amount):
  """Calculates 10% tax on an amount."""
  return amount * 0.10

print("Without @wraps - Name:", calculate_tax.__name__)  # Output: wrapper (Lost!)
print("Without @wraps - Doc:", calculate_tax.__doc__)    # Output: Wrapper docstring (Lost!)


# Example 2: WITH @wraps (Metadata is preserved!)
def good_logger(func):
  @wraps(func)
  def wrapper(*args, **kwargs):
    """Wrapper docstring"""
    print(f"Running {func.__name__}...")
    return func(*args, **kwargs)
  return wrapper

@good_logger
def calculate_discount(price):
  """Calculates a 20% discount on a price."""
  return price * 0.20

print("With @wraps - Name:", calculate_discount.__name__)  # Output: calculate_discount (Preserved!)
print("With @wraps - Doc:", calculate_discount.__doc__)    # Output: Calculates a 20% discount on a price.
print("Discount result:", calculate_discount(100))         # Output: 20.0


# Example 3: Accessing the Original Unwrapped Function via __wrapped__
# @wraps automatically adds a __wrapped__ attribute pointing to the original function.
original_func = calculate_discount.__wrapped__
print("Direct call without logging:", original_func(100))  # Output: 20.0


# ==============================================================================
# PART 3: Closures Retaining State with the nonlocal Keyword
# ==============================================================================
# A closure occurs when a nested (inner) function remembers and accesses variables
# from its enclosing (outer) function's scope even after the outer function has finished executing.
#
# Why 'nonlocal' is needed:
# - By default, an inner function can READ variables from an outer function.
# - However, if the inner function tries to REASSIGN (=, +=, -=) an immutable outer variable
#   (like an int, float, str, or bool), Python treats it as a new local variable and raises
#   UnboundLocalError unless declared with the 'nonlocal' keyword.


# Example 1: Stateful Counter Closure
def make_counter(start=0, step=1):
  count = start  # Enclosing state variable

  def counter():
    nonlocal count  # Allows modifying 'count' in the enclosing scope
    count += step
    return count

  return counter

counter_a = make_counter(start=0, step=1)
counter_b = make_counter(start=100, step=10)

print("Counter A:", counter_a())  # Output: 1
print("Counter A:", counter_a())  # Output: 2
print("Counter B:", counter_b())  # Output: 110 (Independent state!)
print("Counter A:", counter_a())  # Output: 3


# Example 2: Bank Account Closure (Encapsulated Private State)
# Closures can act like lightweight objects with private variables that cannot be
# directly altered from outside the function.
def create_bank_account(initial_balance):
  balance = initial_balance

  def deposit(amount):
    nonlocal balance
    if amount > 0:
      balance += amount
    return balance

  def withdraw(amount):
    nonlocal balance
    if 0 < amount <= balance:
      balance -= amount
      return balance
    return "Insufficient funds"

  def get_balance():
    return balance

  # Return a dictionary of functions sharing the same 'balance' closure state
  return {
    "deposit": deposit,
    "withdraw": withdraw,
    "balance": get_balance
  }

account = create_bank_account(500)
print("After deposit:", account["deposit"](200))     # Output: 700
print("After withdraw:", account["withdraw"](150))   # Output: 550
print("Current balance:", account["balance"]())      # Output: 550


# Example 3: Running Average Calculator Closure
def make_averager():
  total = 0
  count = 0

  def averager(new_value):
    nonlocal total, count
    total += new_value
    count += 1
    return total / count

  return averager

avg = make_averager()
print("Avg after 10:", avg(10))  # Output: 10.0
print("Avg after 20:", avg(20))  # Output: 15.0
print("Avg after 30:", avg(30))  # Output: 20.0


# Example 4: Stateful Decorator Using Closure + nonlocal + @wraps
# Tracks how many times a function has been called.
def call_counter(func):
  calls = 0

  @wraps(func)
  def wrapper(*args, **kwargs):
    nonlocal calls
    calls += 1
    print(f"[Call #{calls}] Executing {func.__name__}")
    return func(*args, **kwargs)

  return wrapper

@call_counter
def fetch_data(endpoint):
  return f"Data from {endpoint}"

print(fetch_data("/users"))
print(fetch_data("/posts"))
