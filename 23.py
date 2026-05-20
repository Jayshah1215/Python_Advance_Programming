# Write a Python program to search for a word in a string using re.search().

import re
text = "Python Programming"
match = re.search(r"Program", text)
if match:
    print(match.group())
    