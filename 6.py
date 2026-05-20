# Write a Python program to check the current position of the file cursor using tell().
with open("data.txt", "r") as f:
    f.read(2)
    print(f.tell())
    