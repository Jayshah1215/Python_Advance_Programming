# Write a Python program to print custom exceptions.
class CustomError(Exception):
    pass

try:
    raise CustomError("Custom Exception Raised")
except CustomError as e:
    print(e)