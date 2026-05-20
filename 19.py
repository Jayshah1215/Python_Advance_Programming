#Write a Python program to show method overloading. 
class MathOp:
    def add(self, a, b, c=0):
        return a + b + c

m = MathOp()
print(m.add(2, 3))
print(m.add(2, 3, 4))
