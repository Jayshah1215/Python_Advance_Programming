#Write a Python program to demonstrate the use of super() in inheritance.

class A:
    def __init__(self):
        print("A")
class B(A):
    def __init__(self):
        super().__init__()
        print("B")

b = B()
