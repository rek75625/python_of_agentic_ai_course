# Python Recursion
# Functions in Python can call themselves — a concept known as “recursion”. Recursion is a
# technique that allows a function to be broken down and operated on more efficiently.

# Syntax:
# def recursiveSyntax(parameter_1, parameter_2, ..., parameterN):
#   if(base_cases involving parameters):
#     return "this data"
#   else:
#     recursive_call = recursiveSyntax(parameter_1 - 1, parameter_2 - 2, parameterN)
#     return recursive_call
#
# Recursive functions are commonly structured to operate on their parameters under two scenarios:
# 1. A recursive_call to the recursiveSyntax() but with smaller values for the parameters.
# 2. One or more base_cases that stop the line of recursive calls and return data that can be
#    aggregated back up the recursive_call chain.


# ==========================================
# 1. Article Example: Counting Down
# ==========================================
# In the example below, a recursive call to sodaCount is made until the count reaches zero,
# printing a message each time:
def sodaCount(count):
    if count == 0:
        print("All of the soda is gone!")
        return
    else:
        print(f"{count} bottles of soda left on the shelf.")
        return sodaCount(count - 1)


print("--- Soda Count ---")
print(sodaCount(5))


# ==========================================
# 2. Suitable Example: Factorial (Aggregating Return Values)
# ==========================================
# Calculates n! = n * (n - 1) * ... * 1
def factorial(n):
    # Base case: 0! and 1! both equal 1
    if n <= 1:
        return 1
    # Recursive call: multiplies current n by the factorial of (n - 1)
    return n * factorial(n - 1)


print("\n--- Factorial ---")
print("5! =", factorial(5))  # Output: 120 (5 * 4 * 3 * 2 * 1)


# ==========================================
# 3. Suitable Example: Sum of a List
# ==========================================
# Breaks a list down one element at a time until the list is empty
def sum_list(numbers):
    # Base case: an empty list has a sum of 0
    if not numbers:
        return 0
    # Recursive call: first item + sum of the remaining items
    return numbers[0] + sum_list(numbers[1:])


print("\n--- Sum of List ---")
print("Sum of [10, 20, 30, 40]:", sum_list([10, 20, 30, 40]))  # Output: 100


# ==========================================
# 4. Suitable Example: Fibonacci Sequence (Multiple Recursive Calls)
# ==========================================
# Returns the nth Fibonacci number (0, 1, 1, 2, 3, 5, 8, 13...)
def fibonacci(n):
    # Base cases: fib(0) = 0, fib(1) = 1
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    # Recursive call: sum of the previous two numbers
    return fibonacci(n - 1) + fibonacci(n - 2)


print("\n--- Fibonacci ---")
print("7th Fibonacci number:", fibonacci(7))  # Output: 13
