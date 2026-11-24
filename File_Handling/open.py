#program 1
#file handling in python

print("File handling reading from a file program")

#opening the file "hello.txt
file = open("hello.txt", "r")

#reading of contents of file
datastr = file.read()
print(datastr)
print(type(datastr))

#reading a single line
l1 = file.readline()
print(l1)

l2 = file.readlines()
print(l2)


