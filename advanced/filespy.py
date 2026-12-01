# Python Files
"""
Files are named locations on the computer’s disk that permanently store information for future use of its
data. They are used to permanently store data in non-volatile memory (e.g. hard disk) as opposed to 
volatile sources like Random Access Memory RAM, which loses its data when the computer is turned off.
"""
# <!-- Python notes formatting | Python file handling, __main__, file methods, context managers with examples -->
# File Handling
# Handling files is a common feature that many languages use to work with the computer’s file system.
# In Python, file handling is possible and usually takes place in the following order:
# 1. Open (or create) the file.
# 2. Perform operations on the file, such as reading or writing to it.
# 3. Close the file to free up any resources used.

# Common File Modes in open(filename, mode):
# 'r'  : Read (default). Opens a file for reading; raises FileNotFoundError if it does not exist.
# 'w'  : Write. Opens a file for writing; creates the file if it does not exist, or truncates (overwrites) it if it does.
# 'a'  : Append. Opens a file for appending at the end; creates the file if it does not exist.
# 'x'  : Exclusive creation. Creates a new file; raises FileExistsError if the file already exists.
# 'b'  : Binary mode (e.g., 'rb', 'wb') for non-text files like images or PDFs.
# 't'  : Text mode (default, e.g., 'rt', 'wt').
# '+'  : Read and write mode (e.g., 'r+', 'w+', 'a+').

# Example
# The small example below demonstrates how one process of file handling could work:

# Create, or overwrite, a file and open for writing
file = open("myfile.txt", "w")
file.write("Hello world!")
file.close()

# Open existing file to read and print text content
file = open("myfile.txt", "r")
first_two_bytes = file.read(2)
next_three_bytes = file.read(3)
the_rest = file.read()
print(first_two_bytes, next_three_bytes, the_rest, sep="\n")
file.close()

# In the first part of the code example, a plain text file named myfile.txt was created and opened in the "w" “write”-mode.
# Then a piece of text was written to the file and closed afterward.
# In the next part, a few calls to the .read() method are assigned to some variables and then each one is printed on a new line:
# He
# llo
#  world!


# Files and the Command Line
# Python files can be run as command line arguments using their filename.
# python example_file.py
#
# Alternate:
# python3 example_file.py
#
# This executes a file’s inner __main__ environment variable, which then runs the code within.
# This code may include variable declarations, operations, and function calls.


# More on __main__
# Any time a .py file is run and interpreted, certain variables are set up and linked with the file.
# This includes __main__ environment variable, which is assigned as the file’s __name__ variable.
# All Python programs feature these variables, which can be verified as in the following example:

# example.py
# import imported_example
#
# if __name__ == '__main__':
#   print('Example file: ' + __name__)
#
# print('Imported example file: ' + imported_example.__name__)

# When python example.py is run on the command line, the following will be printed:
# Example file: __main__
# Imported example file: imported_example_file

# The main file being run, example.py, has its __name__ set to __main__ while the imported_example.py file’s __name__ is literally set to the name of the file.


# All File & File-System Methods with Examples

import os
from pathlib import Path

# Prepare a sample file for demonstrations
with open("sample.txt", "w") as f:
  f.write("Line 1: Python\nLine 2: File Handling\nLine 3: Context Managers\n")


# 1. .write() and .writelines()
# .write() adds text to a file (overwrites in 'w' mode, adds to the end in 'a' mode).
# .writelines() writes a list of strings to a file.
file = open("sample.txt", "a")
file.write("Line 4: Appended line\n")
file.writelines(["Line 5: Extra line A\n", "Line 6: Extra line B\n"])
file.close()


# 2. .read()
# Allows the user to read the contents of an open file (all content or a specific number of characters/bytes).
file = open("sample.txt", "r")
print(file.read(14))  # Reads first 14 characters: "Line 1: Python"
file.close()


# 3. .readline() and .readlines()
# .readline() returns one line of content at a time from an open file.
# .readlines() returns a list containing all lines in the file.
file = open("sample.txt", "r")
first_line = file.readline()
second_line = file.readline()
remaining_lines = file.readlines()
print("First:", first_line.strip())
print("Second:", second_line.strip())
print("Remaining count:", len(remaining_lines))
file.close()


# 4. .seek() and .tell()
# .seek(offset) moves the file handle's cursor/reference point to a specific byte position.
# .tell() returns the current cursor position in bytes.
file = open("sample.txt", "r")
print("Initial position:", file.tell())  # Output: 0
file.seek(8)                             # Move cursor to index 8
print("From index 8:", file.readline().strip())  # Output: Python
file.close()


# 5. .truncate()
# Resizes the file to a given number of bytes (or current cursor position if no size is passed).
file = open("sample.txt", "r+")
file.truncate(22)  # Keeps only the first 22 bytes of the file
file.seek(0)
print("After truncate:", file.read())
file.close()


# 6. .writable() and .readable()
# .writable() returns True if the file was opened in write/append mode ('w', 'a', 'r+'), False in 'r' mode.
# .readable() returns True if the file can be read.
read_file = open("sample.txt", "r")
print("Is readable:", read_file.readable())  # Output: True
print("Is writable:", read_file.writable())  # Output: False
read_file.close()


# 7. .flush() and .close()
# .flush() forces buffered data to be written to disk immediately without closing the file.
# .close() flushes and closes the open file to free system resources.
file = open("sample.txt", "w")
file.write("Flushed content")
file.flush()
print("Is file closed before close():", file.closed)  # Output: False
file.close()
print("Is file closed after close():", file.closed)   # Output: True


# 8. os.remove() and Path.unlink()
# os.remove() deletes a file if it exists (raises FileNotFoundError if missing).
# Path.unlink() (from pathlib) also deletes a file path if it exists.
with open("temp1.txt", "w") as f:
  f.write("Temporary 1")
with open("temp2.txt", "w") as f:
  f.write("Temporary 2")

if os.path.exists("temp1.txt"):
  os.remove("temp1.txt")  # Deletes temp1.txt

temp2_path = Path("temp2.txt")
temp2_path.unlink(missing_ok=True)  # Deletes temp2.txt safely


# 9. os.mkdir() and os.rmdir()
# os.mkdir() creates a single directory.
# os.rmdir() deletes an empty folder/directory if it exists.
if not os.path.exists("temp_folder"):
  os.mkdir("temp_folder")

if os.path.exists("temp_folder"):
  os.rmdir("temp_folder")  # Deletes temp_folder (must be empty)


# Context Managers (The 'with' Statement)
# Context managers allow users to perform operations within a certain overarching context.
# When used with files, the 'with' statement automatically closes the file once the block finishes,
# even if an exception occurs inside the block—eliminating the need to manually call .close().

# Syntax:
# with open("filename.txt", "mode") as variable_name:
#   # Perform file operations here

# Example 1: Writing and Reading safely with a Context Manager
with open("notes.txt", "w") as file:
  file.write("Context managers handle cleanup automatically!\n")
  file.write("No manual file.close() needed.")

with open("notes.txt", "r") as file:
  for line in file:
    print(line.strip())


# Example 2: Opening Multiple Files at Once with a Context Manager
with open("notes.txt", "r") as source, open("notes_copy.txt", "w") as destination:
  content = source.read()
  destination.write(content.upper())


# Example 3: Working with Binary Files (Images / Raw Bytes)
data = bytes([65, 66, 67, 68])  # Represents b'ABCD'
with open("binary_sample.bin", "wb") as bin_file:
  bin_file.write(data)

with open("binary_sample.bin", "rb") as bin_file:
  print("Binary read:", bin_file.read())  # Output: b'ABCD'


# Example 4: Creating a Custom Class-Based Context Manager (__enter__ and __exit__)
class FileLogger:
  def __init__(self, filename, mode):
    self.filename = filename
    self.mode = mode
    self.file = None

  def __enter__(self):
    self.file = open(self.filename, self.mode)
    return self.file

  def __exit__(self, exc_type, exc_val, exc_tb):
    if self.file:
      self.file.close()
    # Returning False lets any exceptions propagate normally
    return False

with FileLogger("custom_log.txt", "w") as log:
  log.write("Logged via custom context manager!\n")


# Example 5: Creating a Function-Based Context Manager with @contextmanager
from contextlib import contextmanager

@contextmanager
def open_and_announce(filename, mode):
  print(f"Opening {filename}...")
  f = open(filename, mode)
  try:
    yield f
  finally:
    f.close()
    print(f"Closed {filename}.")

with open_and_announce("custom_log.txt", "r") as f:
  print("Content:", f.read().strip())

# Clean up generated demo files
for demo_file in ["myfile.txt", "sample.txt", "notes.txt", "notes_copy.txt", "binary_sample.bin", "custom_log.txt"]:
  if os.path.exists(demo_file):
    os.remove(demo_file)
