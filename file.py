PATH = "sample.txt"

import os
#with syntax
with open(PATH, "r+") as file:
    content = file.read()
    print(content)
    # read file specific number of characters
    print(file.read(10))

    print(file.readline())

    file.readlines()

    file.readline()

#write file 

# move file pointer at beginning of file
    print(file.tell())
    file.seek(0)
    print(file.tell())
    file.write("\nhello, world new!")

    file.write("\nWelcome to file handling in Python.\n")

# file.close()

#append file
#file pointer at end of file
    file.seek(0,2)
    file.write("\nThis line is appended.")

# delete file
def delete_file():
    if os.path.exists(PATH):
        os.remove(PATH)
    else:
        print("The file does not exist.")

content = "\n Appending a new line."
def append_file(content):
    with open(PATH, "a") as file:
        file.write(content)
    return file
# append_file(content)

#seek functions
with open(PATH, "r+") as file:
    print("\nSeek Function Demonstration:")
    file.readline()
    print(file.tell())
    file.readline()
    print(file.tell())
    file.seek(0,2)
    print(file.tell())
    file.seek(0)
    print(file.tell())  