# Write a Python program to handle file exceptions and use the finally block for closing
# the file. 
try:
    f = open("data.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("FileNotFoundError")
finally:
    if 'f' in locals() and not f.closed:
        f.close()
        