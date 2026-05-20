# Write a Python program to demonstrate the use of local and
# global variables in a class.

x = "global"

class Demo:
    def show(self):
        y = "local"
        print(x, y)

d = Demo()
d.show()
