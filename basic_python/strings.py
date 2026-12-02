# Python Strings

"""
A string in Python is a sequence of characters contained within a pair of single quotes (') or double quotes("). 
Strings can store words, sentences, or whole paragraphs. 
They can be of any length and can contain letters, numbers, symbols, and spaces.
"""

# Creating a String in Python
# Here’s how a string in Python can be created:

message1 = "I am The King of Muslim World Imran Ahmed Khan Naizi"
message2 = 'I am also The King Imran Khan'

# Other data types such as integers, float, and booleans can also be strings if they are wrapped in quotes:

# Example                   String?
# “2” (with double-quotes)  Yes
# ‘3.6’ (with single-quotes)Yes
# “True” (also in quotes)   Yes
# 7 (integer)               No
# Hello (no quotes)         No
# True (boolean)            No

# Strings are immutable, meaning they cannot change. Every time an operation is performed on a string, a new string is created in memory.


# Accessing the Characters of a String in Python
# A string in Python is a sequence of characters. Like lists, strings support indexing and slicing. This means each character in a string can be individually accessed by index, like with the elements in a list:

myString = "Hello, World!"

var_1 = myString[0]
var_2 = myString[7:]
var_3 = myString[1:4]

print("var_1: " + var_1) # Output: var_1: H
print("var_2: " + var_2) # Output: var_2: World!
print("var_3: " + var_3) # Output: var_3: ell

# If an attempt is made to access an index out of bounds, it will return an IndexError:

name = "phillis"
# name[8] # Throws an IndexError


# Multi-line Strings in Python
# A string in Python can be long or short. For longer text, a multi-line string can be used. Multi-line strings begin and end with three single or double quotes:

my_string = """This is a multi-line string."""


# Escape Characters in a String in Python
# Sometimes, a string in Python may have a character that Python tries to interpret, such as ':

# my_string = 'It's a lovely day!'
# print(my_string)

# This will raise an error, because the interpreter thinks the second ' marks the end of the string:

#   File "main.py", line 1
#     my_string = 'It's a lovely day!'
#                     ^
# SyntaxError: invalid syntax

# These characters can be “escaped” by adding a backslash beforehand. The \ is called an escape character.
# The backslash will not be visible if the string is printed:

my_string = 'It\'s a lovely day!'

print(my_string) # Output: It's a lovely day!

# This problem can be avoided by wrapping strings containing ' characters in double quotes:

my_string = "It's a lovely day!"

print(my_string) # Output: It's a lovely day!

# Python also has a series of non-printing characters that can modify strings. For example, \n adds a new line and \t adds a tab:

note = "I am on top!\nI am on bottom. \n\tI am indented!"

print(note)

# This will output:
# I am on top!
# I am on bottom.
#   I am indented!


# Modifying a String in Python
# Python has special operators to modify strings. For example, + can be used to concatenate strings and * can be used to multiply a string. The keyword in can be used to see if a given character or substring exists in a string:

string_one = "Hello, "
string_two = "World! "
combo = string_one + string_two

print(combo) # Output: Hello, World!

new_combo = combo * 2

print(new_combo) # Output: Hello, World! Hello, World!

if "World" in new_combo:
  print("It's here!") # Output: It's here!

# Strings can also be formatted with either of the following:
# The f/F flag (placed before the opening quotation mark).
# The .format() method (requires manually adding placeholders).


# Comparing Strings in Python
# Python can use comparison operators to compare the contents of two strings. The operators behave as they do with numeric arguments:

# OperatorS  Term                    Description
# ==        Equal                   Returns True if two strings are equal.
# !=        Not equal               Returns True if two strings are not equal.
# <         Less than               Returns True if the left string is lexically prior to the right string.
# >         Greater than            Returns True if the left string comes lexically after the right string.
# <=        Less than or equal to   Returns True if the left string is equal to or lexically prior to the right string.
# >=        Greater than equal to Returns True if the left string is equal to or comes lexically after the right string.

# ==========================================
# 1. String Formatting (f-strings & .format)
# ==========================================

name = "Ali"
score = 95

# Modern & recommended way: f-strings
greeting = f"Hello {name}, your score is {score}!"
print(greeting)  # Output: Hello Ali, your score is 95!

# Math or expressions inside f-strings
print(f"Next year you will aim for {score + 5}%.")  # Output: Next year you will aim for 100%.

# Older way: .format() method
old_style = "Hello {}, your score is {}!".format(name, score)
print(old_style)  # Output: Hello Ali, your score is 95!


# ==========================================
# 2. Comparing Strings in Python
# ==========================================

word1 = "apple"
word2 = "banana"
word3 = "Apple"

print(word1 == "apple")  # True  (Exact match)
print(word1 != word2)    # True  (Different strings)
print(word1 < word2)     # True  ('a' comes before 'b' alphabetically)

# Note: Capital letters have lower ASCII values than lowercase letters!
print(word3 < word1)     # True  ('A' comes before 'a' in ASCII order)


# ==========================================
# 3. Common Built-in String Methods
# ==========================================
# Remember: Strings are immutable, so these return NEW strings!

raw_text = "   python programming is fun!   "

# Changing case
print(raw_text.upper())       # "   PYTHON PROGRAMMING IS FUN!   "
print(raw_text.title())       # "   Python Programming Is Fun!   "

# Removing extra whitespace from start and end
clean_text = raw_text.strip()
print(clean_text)             # "python programming is fun!"

# Replacing parts of a string
updated_text = clean_text.replace("fun", "powerful")
print(updated_text)           # "python programming is powerful!"

# Splitting a string into a list of words
words_list = clean_text.split(" ")
print(words_list)             # ['python', 'programming', 'is', 'fun!']

# Joining a list of strings back into one string
joined_text = "-".join(words_list)
print(joined_text)            # "python-programming-is-fun!"


# ==========================================
# 4. Proving String Immutability
# ==========================================

city = "Lahore"
# city[0] = "B"  # TypeError: 'str' object does not support item assignment

# To "change" it, you must create a new string using slicing + concatenation
new_city = "B" + city[1:]
print(new_city)  # Output: Bahore
print(city)      # Output: Lahore (Original remains unchanged)


# ==========================================
# 5. Negative Indexing & Step Slicing
# ==========================================

language = "Python"

print(language[-1])    # 'n' (Last character)
print(language[-2:])   # 'on' (Last two characters)
print(language[::-1])  # 'nohtyP' (Reverses the entire string!)

