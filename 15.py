#Write a Python program to show multiple inheritance. 
class A:
    def show_a(self): print("A")
class B:
    def show_b(self): print("B")
class C(A, B):
    def show_c(self): print("C")

c = C()
c.show_a()
c.show_b()
c.show_c()