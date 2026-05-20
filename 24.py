# Write a Python program to match a word in a string using re.match().

import re
text = "Python Programming"
match = re.match(r"Python", text)
if match:
    print(match.group())