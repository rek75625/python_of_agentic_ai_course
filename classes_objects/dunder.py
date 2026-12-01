# Python Dunder Methods

"""
Dunder Methods, alternatively known as magic methods, use a special syntax to perform class-specific operations in Python. Here, “dunder” is the short for “double underscores”. The operations that it performs include the following:

Performing arithmetic operations on numeric-type attributes.
Initializing a new class instance and binding any necessary attributes.
Overloading certain methods to make their behaviors unique to that class.
"""

# Syntax
# class ClassName:
#   def __methodname__(self, param1, param2, ... paramN):
#     # Method body here

# The methodname is all lowercase even if there is more than one word in the name.
# The first parameter, self, is never explicitly passed as an argument because it refers to the class instance the method would be called against.
# However, any parameters defined afterward (param1, param2, ... paramN) must be passed as arguments when the dunder method is called.


# Example
# The following example showcases the __init__() dunder method used for the Home class.
# This particular method will be called each time a new instance of Home is created, binding the values of any attributes that were passed:

class Home:
  def __init__(self, rooms):
    self.rooms = rooms

myHome = Home(4)


# Dunder Methods (Magic Methods)

# 1. Object Creation and Initialization

# __new__()
# Creates and returns a new instance of a class before __init__() runs.
class Singleton:
  _instance = None

  def __new__(cls):
    if cls._instance is None:
      cls._instance = super().__new__(cls)
    return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2) # Output: True

# __init__()
# Initializes a newly created object and is called each time a new class instance is created.
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p = Person("Alice", 30)
print(p.name, p.age) # Output: Alice 30

# __del__()
# Called when an object is about to be destroyed (garbage collected).
class Resource:
  def __del__(self):
    print("Resource cleaned up")


# 2. String Representation

# __repr__()
# Returns an unambiguous, developer-friendly string representation of the object.
class Book:
  def __init__(self, title):
    self.title = title

  def __repr__(self):
    return f"Book('{self.title}')"

b = Book("1984")
print(repr(b)) # Output: Book('1984')

# __str__()
# Returns a reader-friendly string representation of a class object (used by print() and str()).
class Movie:
  def __init__(self, title, year):
    self.title = title
    self.year = year

  def __str__(self):
    return f"{self.title} ({self.year})"

m = Movie("Inception", 2010)
print(m) # Output: Inception (2010)


# 3. Container and Sequence Methods

# __len__()
# Returns the length of the object when len() is called.
class Playlist:
  def __init__(self, songs):
    self.songs = songs

  def __len__(self):
    return len(self.songs)

pl = Playlist(["Song A", "Song B", "Song C"])
print(len(pl)) # Output: 3

# __getitem__()
# Allows indexing and slicing (e.g., obj[key]).
class Team:
  def __init__(self, members):
    self.members = members

  def __getitem__(self, index):
    return self.members[index]

t = Team(["Ali", "Sara", "Zain"])
print(t[1]) # Output: Sara

# __setitem__()
# Allows assigning values using index/key notation (e.g., obj[key] = value).
class CustomList:
  def __init__(self, data):
    self.data = data

  def __setitem__(self, index, value):
    self.data[index] = value

cl = CustomList([10, 20, 30])
cl[1] = 99
print(cl.data) # Output: [10, 99, 30]

# __delitem__()
# Allows deleting items using del obj[key].
class Cart:
  def __init__(self, items):
    self.items = items

  def __delitem__(self, index):
    del self.items[index]

c = Cart(["Apple", "Bread", "Milk"])
del c[0]
print(c.items) # Output: ['Bread', 'Milk']

# __contains__()
# Defines behavior for the 'in' membership operator.
class Inventory:
  def __init__(self, items):
    self.items = items

  def __contains__(self, item):
    return item in self.items

inv = Inventory(["sword", "shield"])
print("sword" in inv) # Output: True

# __iter__() and __next__()
# Makes an object iterable in loops (e.g., for x in obj).
class Counter:
  def __init__(self, max_val):
    self.max_val = max_val
    self.current = 0

  def __iter__(self):
    return self

  def __next__(self):
    if self.current < self.max_val:
      self.current += 1
      return self.current
    raise StopIteration

for num in Counter(3):
  print(num) # Output: 1, 2, 3


# 4. Arithmetic Operators

# __add__() (+), __sub__() (-), __mul__() (*), __truediv__() (/)
# Defines how arithmetic operators behave on custom objects.
class Vector:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def __add__(self, other):
    return Vector(self.x + other.x, self.y + other.y)

  def __sub__(self, other):
    return Vector(self.x - other.x, self.y - other.y)

  def __mul__(self, scalar):
    return Vector(self.x * scalar, self.y * scalar)

  def __repr__(self):
    return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 1)
print(v1 + v2) # Output: Vector(6, 4)
print(v1 - v2) # Output: Vector(-2, 2)
print(v1 * 3)  # Output: Vector(6, 9)


# 5. Comparison Operators

# __eq__() (==), __ne__() (!=), __lt__() (<), __gt__() (>), __le__() (<=), __ge__() (>=)
# Defines how comparison operators compare two instances.
class Box:
  def __init__(self, volume):
    self.volume = volume

  def __eq__(self, other):
    return self.volume == other.volume

  def __lt__(self, other):
    return self.volume < other.volume

  def __gt__(self, other):
    return self.volume > other.volume

b1 = Box(10)
b2 = Box(20)
print(b1 == b2) # Output: False
print(b1 < b2)  # Output: True
print(b2 > b1)  # Output: True


# 6. Callable Objects & Context Managers

# __call__()
# Allows an instance of a class to be called like a regular function.
class Greeter:
  def __init__(self, greeting):
    self.greeting = greeting

  def __call__(self, name):
    return f"{self.greeting}, {name}!"

greet = Greeter("Hello")
print(greet("World")) # Output: Hello, World!

# __enter__() and __exit__()
# Allows an object to be used with the 'with' statement (context manager).
class ManagedFile:
  def __enter__(self):
    print("Opening file")
    return self

  def __exit__(self, exc_type, exc_val, exc_tb):
    print("Closing file")

with ManagedFile() as mf:
  print("Working with file")
# Output:
# Opening file
# Working with file
# Closing file

