# Write a Python program to handle exceptions in a calculator. 
try:
    a = float(input())
    op = input()
    b = float(input())
    if op == '+':
        print(a + b)
    elif op == '-':
        print(a - b)
    elif op == '*':
        print(a * b)
    elif op == '/':
        print(a / b)
except ZeroDivisionError:
    print("ZeroDivisionError")
except ValueError:
    print("ValueError")
    