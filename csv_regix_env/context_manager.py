# ==============================================================================
# File 5: Context Managers & Custom Iterators (context_managers.py)
# ==============================================================================
# Context Managers manage setup and cleanup actions automatically using the 'with' statement
# (such as closing files, releasing database connections, or timing code blocks),
# guaranteeing cleanup runs even if an error occurs inside the block.
#
# Iterators are objects that implement the iterator protocol (__iter__ and __next__)
# to produce values one at a time.

import time
from contextlib import contextmanager, suppress


# ==============================================================================
# PART 1: Class-Based Context Managers (__enter__ and __exit__)
# ==============================================================================
# - __enter__(self): Runs at the start of the 'with' block; its return value is bound to 'as var'.
# - __exit__(self, exc_type, exc_val, exc_tb): Runs when exiting the 'with' block.
#   If an exception occurred, exc_type/exc_val/exc_tb hold error details.
#   Returning False propagates the exception; returning True suppresses it.

# Example 1: Execution Timer Context Manager
class CodeTimer:
  def __init__(self, label: str):
    self.label = label
    self.start = 0.0

  def __enter__(self):
    self.start = time.perf_counter()
    print(f"[{self.label}] Timer started...")
    return self

  def __exit__(self, exc_type, exc_val, exc_tb):
    elapsed = time.perf_counter() - self.start
    print(f"[{self.label}] Finished in {elapsed:.5f} seconds.")
    return False  # Do not suppress exceptions

with CodeTimer("Sum Calculation"):
  total = sum(i * i for i in range(100_000))
  print("Calculated total:", total)


# Example 2: Simulated Database / API Session Context Manager
class DatabaseSession:
  def __init__(self, db_name: str):
    self.db_name = db_name
    self.connected = False

  def __enter__(self):
    self.connected = True
    print(f"\nConnected to '{self.db_name}'")
    return self

  def query(self, sql: str) -> str:
    if not self.connected:
      raise RuntimeError("Database is not connected!")
    return f"Results for [{sql}]"

  def __exit__(self, exc_type, exc_val, exc_tb):
    self.connected = False
    if exc_type:
      print(f"Error occurred ({exc_val}) -> Rolling back transaction...")
    print(f"Closed connection to '{self.db_name}'")
    return False

with DatabaseSession("agents_db") as db:
  print(db.query("SELECT * FROM users"))


# ==============================================================================
# PART 2: Function-Based Context Managers (@contextmanager)
# ==============================================================================
# Using @contextmanager from 'contextlib' lets you write a context manager as a
# generator function:
# - Code BEFORE 'yield' runs in __enter__
# - The yielded value is passed to 'as var'
# - Code AFTER 'yield' (inside finally:) runs in __exit__

@contextmanager
def temporary_env_var(key: str, value: str):
  import os
  old_value = os.environ.get(key)
  os.environ[key] = value
  try:
    yield value
  finally:
    if old_value is None:
      del os.environ[key]
    else:
      os.environ[key] = old_value

import os
print("\nBefore context manager, TEMP_MODE =", os.getenv("TEMP_MODE"))
with temporary_env_var("TEMP_MODE", "testing") as val:
  print("Inside context manager, TEMP_MODE =", os.getenv("TEMP_MODE"))
print("After context manager, TEMP_MODE =", os.getenv("TEMP_MODE"))


# Built-in contextlib.suppress() helper (cleanly ignores expected exceptions):
with suppress(FileNotFoundError):
  os.remove("file_that_does_not_exist.txt")
print("Safely suppressed FileNotFoundError with contextlib.suppress!")


# ==============================================================================
# PART 3: Custom Iterators (__iter__ and __next__)
# ==============================================================================
# Any object that implements __iter__() (returns self) and __next__() (returns next item
# or raises StopIteration) can be used in 'for' loops, list(), sum(), etc.

class CountdownIterator:
  def __init__(self, start: int):
    self.current = start

  def __iter__(self):
    return self

  def __next__(self):
    if self.current <= 0:
      raise StopIteration
    value = self.current
    self.current -= 1
    return value

print("\nCustom CountdownIterator:")
for num in CountdownIterator(5):
  print(" ", num)


# Example 4: Batch / Chunk Iterator (Useful for splitting AI prompts or datasets)
class BatchIterator:
  def __init__(self, data: list, batch_size: int):
    self.data = data
    self.batch_size = batch_size
    self.index = 0

  def __iter__(self):
    return self

  def __next__(self):
    if self.index >= len(self.data):
      raise StopIteration
    batch = self.data[self.index : self.index + self.batch_size]
    self.index += self.batch_size
    return batch

items = ["doc1", "doc2", "doc3", "doc4", "doc5", "doc6", "doc7"]
print("\nBatchIterator (chunks of 3):")
for batch in BatchIterator(items, batch_size=3):
  print(" ", batch)
