#Write a Python program to show hierarchical inheritance. 
class A:
    def show_a(self): print("A")
class B(A):
    def show_b(self): print("B")
class C(A):
    def show_c(self): print("C")

b = B()
c = C()
b.show_a()
c.show_a()