# <!-- Python notes formatting | Python math module functions and constants with code examples -->
# Python Math Module
"""
# Python has a built-in math module that we can use for mathematical tasks.
# This module provides access to the mathematical functions defined by the C standard.
# The following functions are provided by this module. Except when explicitly noted otherwise, 
# all return values are floats.
"""

import math


# ==============================================================================
# 1. Rounding, Absolute Value & Sign Functions
# ==============================================================================

# math.ceil(x)
# Takes in a numeric data type and rounds the value up to the nearest integer.
print("ceil(4.2):", math.ceil(4.2))        # Output: 5
print("ceil(-4.2):", math.ceil(-4.2))      # Output: -4

# math.floor(x)
# Returns the largest integer less than or equal to the input.
print("floor(4.8):", math.floor(4.8))      # Output: 4
print("floor(-4.8):", math.floor(-4.8))    # Output: -5

# math.fabs(x)
# Computes the absolute value of a number and returns it as a floating-point value.
print("fabs(-7.5):", math.fabs(-7.5))      # Output: 7.5

# math.copysign(x, y)
# Takes two numeric values and returns a float with the magnitude (absolute value) of x and the sign of y.
print("copysign(5, -3):", math.copysign(5, -3))   # Output: -5.0
print("copysign(-5, 3):", math.copysign(-5, 3))   # Output: 5.0


# ==============================================================================
# 2. Power, Roots, Logarithms & Exponential Functions
# ==============================================================================

# math.pow(x, y)
# Returns the float value of x raised to the power of y.
print("\npow(2, 3):", math.pow(2, 3))      # Output: 8.0

# math.sqrt(x)
# Calculates the square root of a given number.
print("sqrt(25):", math.sqrt(25))          # Output: 5.0

# math.exp(x)
# Returns e raised to the power of x (e^x).
print("exp(2):", math.exp(2))              # Output: 7.38905609893065

# math.log(x, [base])
# Returns the natural logarithm (base e) of a number, or the logarithm of a number to the given base.
print("log(math.e):", math.log(math.e))    # Output: 1.0
print("log(100, 10):", math.log(100, 10))  # Output: 2.0
print("log(8, 2):", math.log(8, 2))        # Output: 3.0


# ==============================================================================
# 3. Combinatorics, Number Theory & Precision Arithmetic
# ==============================================================================

# math.factorial(n)
# Returns the factorial of a non-negative integer n (n!).
print("\nfactorial(5):", math.factorial(5))      # Output: 120

# math.comb(n, k)
# Calculates the number of ways to choose k items from n items without regard to order or repetition (nCk).
print("comb(5, 2):", math.comb(5, 2))            # Output: 10

# math.gcd(*integers)
# Returns the Greatest Common Divisor (GCD) of two or more integers.
print("gcd(48, 18):", math.gcd(48, 18))          # Output: 6
print("gcd(48, 18, 30):", math.gcd(48, 18, 30))  # Output: 6

# math.fsum(iterable)
# Computes the precise floating-point sum of an iterable of numbers (avoids floating-point drift).
values = [0.1] * 10
print("Standard sum([0.1]*10):", sum(values))     # Output: 0.9999999999999999
print("Precise fsum([0.1]*10):", math.fsum(values)) # Output: 1.0

# math.remainder(x, y)
# Returns the IEEE 754-style remainder of x divided by y (difference between x and closest integer multiple of y).
print("remainder(10, 3):", math.remainder(10, 3)) # Output: 1.0
print("remainder(11, 3):", math.remainder(11, 3)) # Output: -1.0 (since 11 is closer to 12)

# math.frexp(x)
# Returns the mantissa and the exponent of a given number as a tuple (m, e) where x == m * (2 ** e).
print("frexp(8):", math.frexp(8))                # Output: (0.5, 4) -> 0.5 * 2^4 = 8.0


# ==============================================================================
# 4. Trigonometric & Angle Conversion Functions
# ==============================================================================

# math.radians(x) & math.degrees(x)
# radians(): Returns the radian equivalent of an input angle given in degrees.
# degrees(): Returns the degree equivalent of an input angle given in radians.
rad_90 = math.radians(90)
print("\nradians(90):", rad_90)                  # Output: 1.5707963267948966 (pi / 2)
print("degrees(pi):", math.degrees(math.pi))     # Output: 180.0

# math.sin(x), math.cos(x), math.tan(x)
# Returns the sine, cosine, and tangent of input numeric x, measured in radians.
angle = math.radians(30)
print("sin(30 deg):", round(math.sin(angle), 4)) # Output: 0.5
print("cos(60 deg):", round(math.cos(math.radians(60)), 4)) # Output: 0.5
print("tan(45 deg):", round(math.tan(math.radians(45)), 4)) # Output: 1.0

# math.asin(x), math.acos(x), math.atan(x), math.atan2(y, x)
# asin(): Returns arcsine in radians between -pi/2 and pi/2 for inputs from -1 to 1.
# acos(): Returns arccosine in radians between 0 and pi for inputs from -1 to 1.
# atan(): Returns arctangent in radians between -pi/2 and pi/2.
# atan2(y, x): Returns arctangent of y / x in radians between -pi and pi (handles signs of both quadrants).
print("asin(1):", math.asin(1))                  # Output: 1.5707963267948966 (pi / 2)
print("acos(0):", math.acos(0))                  # Output: 1.5707963267948966 (pi / 2)
print("atan(1):", math.atan(1))                  # Output: 0.7853981633974483 (pi / 4)
print("atan2(1, -1):", math.atan2(1, -1))        # Output: 2.356194490192345 (3*pi / 4)


# ==============================================================================
# 5. Hyperbolic & Inverse Hyperbolic Functions
# ==============================================================================

# math.sinh(x), math.cosh(x), math.tanh(x)
# Compute the hyperbolic sine, cosine, and tangent for a specified numeric input.
print("\ncosh(0):", math.cosh(0))                # Output: 1.0
print("sinh(1):", round(math.sinh(1), 4))        # Output: 1.1752
print("tanh(1):", round(math.tanh(1), 4))        # Output: 0.7616

# math.asinh(x), math.acosh(x), math.atanh(x)
# Compute the inverse hyperbolic sine, cosine (x >= 1), and tangent (-1 < x < 1).
print("asinh(1):", round(math.asinh(1), 4))      # Output: 0.8814
print("acosh(1):", math.acosh(1))                # Output: 0.0
print("atanh(0.5):", round(math.atanh(0.5), 4))  # Output: 0.5493


# ==============================================================================
# 6. Special Functions (Error Functions)
# ==============================================================================

# math.erf(x) & math.erfc(x)
# erf(): Returns the Gauss error function of a number.
# erfc(): Finds the complementary error function of a number (1 - erf(x)).
print("\nerf(1):", round(math.erf(1), 4))        # Output: 0.8427
print("erfc(1):", round(math.erfc(1), 4))        # Output: 0.1573


# ==============================================================================
# 7. Floating-Point Validation & Comparison Functions
# ==============================================================================

# math.isclose(a, b, rel_tol=1e-09, abs_tol=0.0)
# Determines if two floating-point numbers are close to each other within a specified tolerance.
a = 0.1 + 0.2
b = 0.3
print("\n0.1 + 0.2 == 0.3:", a == b)             # Output: False (due to floating-point precision)
print("isclose(0.1 + 0.2, 0.3):", math.isclose(a, b)) # Output: True

# math.isfinite(x), math.isinf(x), math.isnan(x)
# isfinite(): Checks whether a given number is finite (neither infinity nor NaN).
# isinf(): Returns True if the given value is positive or negative infinity.
# isnan(): Returns True if the given value is "Not a Number" (NaN).
print("isfinite(100):", math.isfinite(100))      # Output: True
print("isinf(math.inf):", math.isinf(math.inf))  # Output: True
print("isnan(math.nan):", math.isnan(math.nan))  # Output: True


# ==============================================================================
# 8. Bonus: Important Mathematical Constants & Extra Useful Functions
# ==============================================================================

# Constants in the math module:
print("\nmath.pi:", math.pi)                     # 3.141592653589793
print("math.e:", math.e)                       # 2.718281828459045
print("math.tau:", math.tau)                   # 6.283185307179586 (2 * pi)
print("math.inf:", math.inf)                   # Floating-point positive infinity
print("math.nan:", math.nan)                   # Floating-point "Not a Number"

# Extra practical math functions:
print("perm(5, 2) [Permutations]:", math.perm(5, 2))         # Output: 20
print("lcm(12, 15) [Least Common Multiple]:", math.lcm(12, 15)) # Output: 60
print("hypot(3, 4) [Euclidean hypotenuse]:", math.hypot(3, 4))  # Output: 5.0
print("trunc(4.9) [Truncate toward zero]:", math.trunc(4.9))    # Output: 4
