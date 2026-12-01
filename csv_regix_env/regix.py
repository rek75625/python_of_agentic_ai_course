# Python Regular Expressions
# Regex, short for regular expressions, is a powerful system for searching text.
# Regular expressions are implemented in a variety of languages including Java and Python.

# Syntax:
# Regular expressions are accessed by importing the re module:
import re

# For the most part, regex patterns are expressed with raw string notation (hence, the preceding r character).
regex = r"this is a regex pattern"


# ==========================================
# Regular Expressions Methods & Suitable Examples
# ==========================================

# 1. Metacharacters
# Matches or qualifies regular character patterns or other expressions.
# Common metacharacters:
# \d (digit), \w (word char), + (one or more), * (zero or more), ^ (start), $ (end), . (any char)
sample_log = "Order #402 confirmed on 2026-11-30 for user_99"
order_id = re.search(r"#\d+", sample_log)
print("1. Metacharacters (#\\d+):", order_id.group() if order_id else "No match")


# 2. re.findall()
# Returns a list of every pattern match that occurs in a given string.
text_emails = "Contact support@example.com or sales@company.org for help."
emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text_emails)
print("2. re.findall():", emails)


# 3. re.match()
# Returns a matching character pattern ONLY at the beginning of a given string.
code_string = "PY-2026-Course"
match_start = re.match(r"PY-\d{4}", code_string)
print("3. re.match() at start:", match_start.group() if match_start else "No match")

# Note: re.match() returns None if the pattern is not at index 0
no_match_mid = re.match(r"Course", code_string)
print("   re.match() in middle:", no_match_mid)


# 4. re.search()
# Returns the first match of a character pattern anywhere in a given string.
sentence = "The flight departs at 14:30 and arrives at 18:45."
first_time = re.search(r"\d{2}:\d{2}", sentence)
if first_time:
    print(
        f"4. re.search(): Found '{first_time.group()}' at index {first_time.start()}-{first_time.end()}"
    )


# 5. re.split()
# Divides a string into substrings at each occurrence of the specified character(s).
messy_data = "apple, banana; cherry | mango   orange"
clean_fruits = re.split(r"[,;|]\s*|\s+", messy_data)
print("5. re.split():", clean_fruits)


# 6. re.sub()
# Replaces matching substrings with a new string for all occurrences, or a specified number.
phone_text = "Call me at 555-123-4567 or 555-987-6543."
masked_text = re.sub(r"\d{3}-\d{3}-\d{4}", "[REDACTED]", phone_text)
print("6. re.sub() all:", masked_text)

# Replacing only the first occurrence using the 'count' parameter:
masked_first = re.sub(r"\d{3}-\d{3}-\d{4}", "[REDACTED]", phone_text, count=1)
print("   re.sub() count=1:", masked_first)
