#  Write a Python program to show multilevel inheritance. 
class A:
    def show_a(self): print("A")
class B(A):
    def show_b(self): print("B")
class C(B):
    def show_c(self): print("C")

c = C()
c.show_a()
c.show_b()
c.show_c()
