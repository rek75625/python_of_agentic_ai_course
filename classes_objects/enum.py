# Python enum
"""
Enum (short for enumeration) is a class in Python used to define a set of named, immutable constants. 
Enumerations improve code readability and maintainability by replacing magic numbers or strings 
with meaningful names. Enums are part of Python’s built-in enum module, introduced in Python 3.4.

Note: Magic numbers are unclear, hardcoded values in code. For example, 80 in a speed-checking 
program might be confusing. Replacing it with an enum constant, like SpeedLimit.HIGHWAY, 
makes the code easier to read and maintain.
"""
# Syntax
# from enum import Enum
#
# class EnumName(Enum):
#   MEMBER1 = value1
#   MEMBER2 = value2
#
# EnumName: The name of the enum class.
# MEMBER1, MEMBER2: Names of the constants.
# value1, value2: Values assigned to the constants (e.g. numbers or strings).

# enum Module
# The enum module provides the Enum class for creating enumerations. It also includes:
# IntEnum: Ensures that the values of the enumeration are integers.
# Flag: Allows combining constants with bitwise operations.
# Auto (auto()): Automatically assigns values to the enumeration members.

# Enums also provide properties/attributes like:
# .name: Returns the name of the enum member (as a string).
# .value: Returns the value assigned to the enum member.

# Example
# This example demonstrates how to create an enum for days of the week with integer values:

from enum import Enum, IntEnum, Flag, auto, unique

class Weekday(Enum):
  MONDAY = 1
  TUESDAY = 2
  WEDNESDAY = 3

# Accessing members
print(Weekday.MONDAY)
print(Weekday.MONDAY.name)
print(Weekday.MONDAY.value)

# Iterating through members
for day in Weekday:
  print(day)

# This example results in the following output:
# Weekday.MONDAY
# MONDAY
# 1
# Weekday.MONDAY
# Weekday.TUESDAY
# Weekday.WEDNESDAY


# More Examples of Enum Features

# 1. Using auto() to automatically assign values
class Color(Enum):
  RED = auto()    # 1
  GREEN = auto()  # 2
  BLUE = auto()   # 3

print(Color.RED.value)    # Output: 1
print(Color.GREEN.value)  # Output: 2


# 2. Using IntEnum (members behave like integers and can be compared to ints)
class HttpStatus(IntEnum):
  OK = 200
  NOT_FOUND = 404
  SERVER_ERROR = 500

print(HttpStatus.OK == 200)       # Output: True
print(HttpStatus.NOT_FOUND + 1)   # Output: 405


# 3. Using Flag (supports bitwise operations like |, &, ~, ^)
class Permission(Flag):
  READ = auto()     # 1
  WRITE = auto()    # 2
  EXECUTE = auto()  # 4

user_perm = Permission.READ | Permission.WRITE
print(user_perm)                          # Output: Permission.READ|WRITE
print(Permission.READ in user_perm)       # Output: True
print(Permission.EXECUTE in user_perm)    # Output: False


# 4. Accessing Enum members by value or name
print(Weekday(2))           # Output: Weekday.TUESDAY (lookup by value)
print(Weekday['WEDNESDAY']) # Output: Weekday.WEDNESDAY (lookup by name)


# 5. Enforcing unique values with @unique decorator
@unique
class Direction(Enum):
  NORTH = 'N'
  SOUTH = 'S'
  EAST = 'E'
  WEST = 'W'
  # UP = 'N'  # Would raise ValueError: duplicate values found


# 6. Adding custom methods to an Enum
class Planet(Enum):
  MERCURY = (3.303e+23, 2.4397e6)
  EARTH = (5.976e+24, 6.37814e6)

  def __init__(self, mass, radius):
    self.mass = mass
    self.radius = radius

  def surface_gravity(self):
    G = 6.67300E-11
    return G * self.mass / (self.radius * self.radius)

print(f"{Planet.EARTH.surface_gravity():.2f}") # Output: 9.80


# All Dunder Methods Used With or Inside Enums (with Examples)

# 1. __new__() & __init__()
# Used to customize instance creation and initialize multiple attributes per member.
class Coordinate(Enum):
  ORIGIN = (0, 0)
  POINT_A = (3, 4)

  def __new__(cls, x, y):
    obj = object.__new__(cls)
    obj._value_ = (x, y)
    return obj

  def __init__(self, x, y):
    self.x = x
    self.y = y

print(Coordinate.POINT_A.x, Coordinate.POINT_A.y) # Output: 3 4


# 2. __str__() & __repr__()
# Customize how an Enum member is displayed when printed or inspected.
class Role(Enum):
  ADMIN = 1
  GUEST = 2

  def __str__(self):
    return f"Role: {self.name.title()}"

  def __repr__(self):
    return f"<Role.{self.name}: {self.value}>"

print(str(Role.ADMIN))   # Output: Role: Admin
print(repr(Role.ADMIN))  # Output: <Role.ADMIN: 1>


# 3. _generate_next_value_() (Special Enum hook for auto())
# Customizes what value auto() assigns to each member.
class LowercaseNameEnum(Enum):
  def _generate_next_value_(name, start, count, last_values):
    return name.lower()

class Fruit(LowercaseNameEnum):
  APPLE = auto()
  BANANA = auto()

print(Fruit.APPLE.value)  # Output: apple


# 4. _missing_() (Special Enum hook for missing lookups)
# Handles fallback behavior when looking up a value not directly defined.
class CaseInsensitiveColor(Enum):
  RED = "red"
  BLUE = "blue"

  @classmethod
  def _missing_(cls, value):
    if isinstance(value, str):
      for member in cls:
        if member.value == value.lower():
          return member
    return None

print(CaseInsensitiveColor("RED")) # Output: CaseInsensitiveColor.RED


# 5. Built-in Enum Class Dunder Operations (__iter__, __len__, __getitem__, __contains__, __call__, __members__)
class Season(Enum):
  SPRING = 1
  SUMMER = 2
  AUTUMN = 3
  WINTER = 4

# __len__(): Count total members in the Enum
print(len(Season))                    # Output: 4

# __iter__(): Loop through all members
print([s.name for s in Season])       # Output: ['SPRING', 'SUMMER', 'AUTUMN', 'WINTER']

# __getitem__(): Access member by string name
print(Season["SUMMER"])               # Output: Season.SUMMER

# __call__(): Access member by value
print(Season(3))                      # Output: Season.AUTUMN

# __contains__(): Check if a member belongs to the Enum
print(Season.WINTER in Season)        # Output: True

# __members__: MappingProxyType containing all names (including aliases)
print(Season.__members__)             # Output: {'SPRING': <Season.SPRING: 1>, ...}


# 6. Comparison & Hashing Dunder Methods (__eq__, __hash__, __lt__)
# Standard Enum supports identity/equality (__eq__) and hashing (__hash__) for dict keys/sets.
# Ordering (__lt__, __gt__) can be added manually if needed.
class Priority(Enum):
  LOW = 1
  MEDIUM = 2
  HIGH = 3

  def __lt__(self, other):
    if self.__class__ is other.__class__:
      return self.value < other.value
    return NotImplemented

# __eq__ and __hash__
task_priorities = {Priority.HIGH: "Urgent"}
print(Priority.LOW == Priority.LOW)   # Output: True
print(task_priorities[Priority.HIGH]) # Output: Urgent

# __lt__
print(Priority.LOW < Priority.HIGH)   # Output: True


# 7. Bitwise Dunder Methods on Flag (__or__, __and__, __xor__, __invert__)
# Automatically implemented on Flag enums to combine and manipulate flags.
class Style(Flag):
  BOLD = 1
  ITALIC = 2
  UNDERLINE = 4

# __or__ (|)
text_style = Style.BOLD | Style.ITALIC
print(text_style)                     # Output: Style.BOLD|ITALIC

# __and__ (&)
print(text_style & Style.BOLD)        # Output: Style.BOLD

# __xor__ (^)
print(text_style ^ Style.ITALIC)      # Output: Style.BOLD

# __invert__ (~)
print(~Style.BOLD)                    # Output: Style.ITALIC|UNDERLINE


# 8. Arithmetic Dunder Methods on IntEnum (__add__, __sub__, __mul__)
# Inherited from int, allowing IntEnum members to work in math expressions.
class Coin(IntEnum):
  PENNY = 1
  NICKEL = 5
  DIME = 10

total_cents = Coin.DIME + Coin.NICKEL # Uses __add__
print(total_cents)                    # Output: 15
