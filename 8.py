# Write a Python program to handle multiple exceptions (e.g., file not found, division by zero).
try:
    with open("missing.txt", "r") as f:
        print(f.read())
    print(1 / 0)
except FileNotFoundError:
    print("FileNotFoundError")
except ZeroDivisionError:
    print("ZeroDivisionError")