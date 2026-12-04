import os

f = open("files/another-folder/test.txt")
#print(f.read(10))
#firstChar = f.read(5)
#print(f.readline())
#print(f.readline())
#f.close()
#a flag is for appending texts in a file
# w flag is for overwritting an existing text
# r flag is for reading a text
# x flag is for creating a new file.
"""with open("files/another-folder/test.txt", "a") as file:
    file.write("Today is the first day of the month")

with open("files/another-folder/test.txt") as secondFile:
    print(secondFile.read())"""

"""with open("files/another-folder/test.txt", "w") as file:
    file.write("Oh my gosh, I have removed the existing text")
with open("files/another-folder/test.txt", "r") as file:
    print(file.read()) 

#file = open("Ivan.txt", "x")
with open("Ivan.txt", "a") as file:
    file.write("My name is Ivan")"""

if os.path.exists("Ivan.txt"):
    os.remove("Ivan.txt")
print(os.name)
print(os.cpu_count())
print(os.environ.get("PROCESSOR_ARCHITECTURE"))
print(os.popen("systeminfo").read())

