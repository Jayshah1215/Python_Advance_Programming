# Write a Python program to show single inheritance. 
class A:
    def show_a(self): print("A")
class B(A):
    def show_b(self): print("B")

b = B()
b.show_a()
b.show_b()
