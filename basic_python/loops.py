# <!-- Python notes formatting | Python loops (while, for, nested, break, continue, pass) with code examples -->
# Python Loops
"""
# A loop is a control structure that can execute a statement or group of statements repeatedly.
# Python has three types of loops: while loops, for loops, and nested loops.


# ==============================================================================
# 1. While Loops
# ==============================================================================
# A while loop will repeatedly execute a code block as long as a condition evaluates to True.
# The condition of a while loop is always checked first before the block of code runs.
# If the condition is not met initially, then the code block will never run.

# Syntax:
# while condition:
#   # Code inside
"""

# This loop will only run 1 time:
hungry = True

while hungry:
  print("Time to eat!")
  hungry = False

# This loop will run 5 times:
i = 1

while i < 6:
  print(i)
  i = i + 1


# ==============================================================================
# 2. For Loop
# ==============================================================================
# A for loop can be used to iterate over and perform an action one time for each element in a list (or any iterable).
# Proper for loop syntax assigns a temporary value, the current item of the list, to a variable on each successive iteration:
# for <temporary value> in <a list>:
# for loop bodies must be indented to avoid an IndentationError.

dog_breeds = ["boxer", "bulldog", "shiba inu"]

# Print each breed:
for breed in dog_breeds:
  print(breed)


# ==============================================================================
# 3. Nested Loops
# ==============================================================================
# Loops can be nested inside other loops.
# Nested loops can be used to access items of lists which are inside other lists.
# The item selected from the outer loop can be used as the list for the inner loop to iterate over.

groups = [["Jobs", "Gates"], ["Newton", "Euclid"], ["Einstein", "Feynman"]]

# This outer loop will iterate over each list in the groups list
for group in groups:
  # This inner loop will go through each name in each list
  for name in group:
    print(name)


# ==============================================================================
# 4. Break Keyword
# ==============================================================================
# In a loop, the break keyword escapes the loop, regardless of the iteration number.
# Once break executes, the program will continue to execute after the loop.

numbers = [0, 254, 2, -1, 3]

for num in numbers:
  if (num < 0):
    print("Negative number detected!")
    break
  print(num)

# In this example, the output would be:
# 0
# 254
# 2
# Negative number detected!


# ==============================================================================
# 5. Continue Keyword
# ==============================================================================
# The continue keyword is used inside a loop to skip the remaining code inside the loop code block
# and begin the next loop iteration.

big_number_list = [1, 2, -1, 4, -5, 5, 2, -9]

# Print only positive numbers:
for i in big_number_list:
  if i < 0:
    continue
  print(i)


# ==============================================================================
# 6. Pass Keyword
# ==============================================================================
# The pass keyword is used as a placeholder statement to allow empty loops, functions, or classes
# to be included in an executable code block without throwing an error.
# This is common when structuring future implementations.

# Nested loop with a placeholder for incomplete logic
for i in range(3):
  for j in range(3):
    if i == j:
      # Placeholder for future implementations
      pass
    else:
      print(f"i: {i}, j:{j}")


# ==============================================================================
# 7. More Possible Examples of Python Loops
# ==============================================================================

# Example A: Using range(start, stop, step) in a for loop
print("\nEven numbers from 2 to 10:")
for even in range(2, 11, 2):
  print(even)

print("\nCountdown using negative step:")
for count in range(5, 0, -1):
  print(count)


# Example B: Looping with enumerate() to get both index and value
languages = ["Python", "JavaScript", "Rust"]
print("\nIndexed languages:")
for index, lang in enumerate(languages, start=1):
  print(f"{index}. {lang}")


# Example C: Looping over multiple sequences simultaneously with zip()
students = ["Ali", "Sara", "Zain"]
grades = [92, 88, 95]
print("\nStudent grades:")
for student, grade in zip(students, grades):
  print(f"{student}: {grade}")


# Example D: Looping over a Dictionary (.items(), .keys(), .values())
prices = {"apple": 1.20, "banana": 0.50, "cherry": 2.50}
print("\nDictionary iteration:")
for item, price in prices.items():
  print(f"{item} costs ${price:.2f}")


# Example E: Loop with an 'else' Clause (for-else and while-else)
# The 'else' block runs ONLY if the loop finishes normally (i.e., did NOT exit via 'break').
target = 7
search_list = [2, 4, 6, 8, 10]
print("\nLoop-else search:")
for n in search_list:
  if n == target:
    print(f"Found {target}!")
    break
else:
  print(f"{target} was not found in the list.")


# Example F: Nested Loop Pattern Printing (Multiplication Table / Grid)
print("\n3x3 Multiplication Table:")
for row in range(1, 4):
  row_output = ""
  for col in range(1, 4):
    row_output += f"{row * col:3d}"
  print(row_output)


# Example G: While Loop with Sentinel Value / Input Simulation (break on stop condition)
commands = ["start", "load", "process", "quit", "ignore_me"]
idx = 0
print("\nProcessing commands until 'quit':")
while idx < len(commands):
  cmd = commands[idx]
  idx += 1
  if cmd == "quit":
    print("Exiting command processor.")
    break
  print(f"Executing: {cmd}")

"""
*********
 *******
  *****
   ***
    *
   ***
  *****
 *******
*********
"""
rows = 5
for i in range(rows,0,-1):
    print(" "*(rows-i) + "*"*(2*i-1))
for i in range(2,rows+1):
    print(" "*(rows-i)+"*"*(2*i-1))
    
    
"""
* * * * * * * 
*           * 
*           * 
*           * 
*           * 
* * * * * * * 
"""

row = 6
col = 7
for i in range(row):
    for j in range(col):
        if i==0 or i ==row-1 or j==0 or j==col-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

"""
- * * - * * - 
* - - * - - * 
* - - - - - * 
- * - - - * - 
- - * - * - - 
- - - * - - - 
"""

for i in range(6):
    for j in range(7):
        if ((i==0 and j%3!=0) or (i==1 and j%3==0) or (i-j==2 or i+j==8)):
            print("*", end=" ") 
        else:
            print("-", end=" ")
    print()
    
# <!-- Python notes formatting | Python loops (while, for, nested, break, continue, pass) with code examples -->
# Python Loops
"""
# A loop is a control structure that can execute a statement or group of statements repeatedly.
# Python has three types of loops: while loops, for loops, and nested loops.


# ==============================================================================
# 1. While Loops
# ==============================================================================
# A while loop will repeatedly execute a code block as long as a condition evaluates to True.
# The condition of a while loop is always checked first before the block of code runs.
# If the condition is not met initially, then the code block will never run.

# Syntax:
# while condition:
#   # Code inside
"""

# This loop will only run 1 time:
hungry = True

while hungry:
  print("Time to eat!")
  hungry = False

# This loop will run 5 times:
i = 1

while i < 6:
  print(i)
  i = i + 1


# ==============================================================================
# 2. For Loop
# ==============================================================================
# A for loop can be used to iterate over and perform an action one time for each element in a list (or any iterable).
# Proper for loop syntax assigns a temporary value, the current item of the list, to a variable on each successive iteration:
# for <temporary value> in <a list>:
# for loop bodies must be indented to avoid an IndentationError.

dog_breeds = ["boxer", "bulldog", "shiba inu"]

# Print each breed:
for breed in dog_breeds:
  print(breed)


# ==============================================================================
# 3. Nested Loops
# ==============================================================================
# Loops can be nested inside other loops.
# Nested loops can be used to access items of lists which are inside other lists.
# The item selected from the outer loop can be used as the list for the inner loop to iterate over.

groups = [["Jobs", "Gates"], ["Newton", "Euclid"], ["Einstein", "Feynman"]]

# This outer loop will iterate over each list in the groups list
for group in groups:
  # This inner loop will go through each name in each list
  for name in group:
    print(name)


# ==============================================================================
# 4. Break Keyword
# ==============================================================================
# In a loop, the break keyword escapes the loop, regardless of the iteration number.
# Once break executes, the program will continue to execute after the loop.

numbers = [0, 254, 2, -1, 3]

for num in numbers:
  if (num < 0):
    print("Negative number detected!")
    break
  print(num)

# In this example, the output would be:
# 0
# 254
# 2
# Negative number detected!


# ==============================================================================
# 5. Continue Keyword
# ==============================================================================
# The continue keyword is used inside a loop to skip the remaining code inside the loop code block
# and begin the next loop iteration.

big_number_list = [1, 2, -1, 4, -5, 5, 2, -9]

# Print only positive numbers:
for i in big_number_list:
  if i < 0:
    continue
  print(i)


# ==============================================================================
# 6. Pass Keyword
# ==============================================================================
# The pass keyword is used as a placeholder statement to allow empty loops, functions, or classes
# to be included in an executable code block without throwing an error.
# This is common when structuring future implementations.

# Nested loop with a placeholder for incomplete logic
for i in range(3):
  for j in range(3):
    if i == j:
      # Placeholder for future implementations
      pass
    else:
      print(f"i: {i}, j:{j}")


# ==============================================================================
# 7. More Possible Examples of Python Loops
# ==============================================================================

# Example A: Using range(start, stop, step) in a for loop
print("\nEven numbers from 2 to 10:")
for even in range(2, 11, 2):
  print(even)

print("\nCountdown using negative step:")
for count in range(5, 0, -1):
  print(count)


# Example B: Looping with enumerate() to get both index and value
languages = ["Python", "JavaScript", "Rust"]
print("\nIndexed languages:")
for index, lang in enumerate(languages, start=1):
  print(f"{index}. {lang}")


# Example C: Looping over multiple sequences simultaneously with zip()
students = ["Ali", "Sara", "Zain"]
grades = [92, 88, 95]
print("\nStudent grades:")
for student, grade in zip(students, grades):
  print(f"{student}: {grade}")


# Example D: Looping over a Dictionary (.items(), .keys(), .values())
prices = {"apple": 1.20, "banana": 0.50, "cherry": 2.50}
print("\nDictionary iteration:")
for item, price in prices.items():
  print(f"{item} costs ${price:.2f}")


# Example E: Loop with an 'else' Clause (for-else and while-else)
# The 'else' block runs ONLY if the loop finishes normally (i.e., did NOT exit via 'break').
target = 7
search_list = [2, 4, 6, 8, 10]
print("\nLoop-else search:")
for n in search_list:
  if n == target:
    print(f"Found {target}!")
    break
else:
  print(f"{target} was not found in the list.")


# Example F: Nested Loop Pattern Printing (Multiplication Table / Grid)
print("\n3x3 Multiplication Table:")
for row in range(1, 4):
  row_output = ""
  for col in range(1, 4):
    row_output += f"{row * col:3d}"
  print(row_output)


# Example G: While Loop with Sentinel Value / Input Simulation (break on stop condition)
commands = ["start", "load", "process", "quit", "ignore_me"]
idx = 0
print("\nProcessing commands until 'quit':")
while idx < len(commands):
  cmd = commands[idx]
  idx += 1
  if cmd == "quit":
    print("Exiting command processor.")
    break
  print(f"Executing: {cmd}")

"""
*********
 *******
  *****
   ***
    *
   ***
  *****
 *******
*********
"""
rows = 5
for i in range(rows,0,-1):
    print(" "*(rows-i) + "*"*(2*i-1))
for i in range(2,rows+1):
    print(" "*(rows-i)+"*"*(2*i-1))
    
    
"""
* * * * * * * 
*           * 
*           * 
*           * 
*           * 
* * * * * * * 
"""

row = 6
col = 7
for i in range(row):
    for j in range(col):
        if i==0 or i ==row-1 or j==0 or j==col-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

"""
- * * - * * - 
* - - * - - * 
* - - - - - * 
- * - - - * - 
- - * - * - - 
- - - * - - - 
"""

for i in range(6):
    for j in range(7):
        if ((i==0 and j%3!=0) or (i==1 and j%3==0) or (i-j==2 or i+j==8)):
            print("*", end=" ") 
        else:
            print("-", end=" ")
    print()