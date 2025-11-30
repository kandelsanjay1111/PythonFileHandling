PATH = "sample.txt"

import os
#with syntax
with open(PATH, "a+") as file:
    content = file.read()
    file.seek(0)
    print(content)
    #read file specific number of characters
    # print(file.read(10))

    print(file.readline())

    file.readlines()

    file.readline()

#write file 

# move file pointer at beginning of file
    file.seek(0)
    file.write("hello, world!")

    file.write("\nWelcome to file handling in Python.")

# file.close()

    print(file)

#append file
#file pointer at end of file
    file.seek(0)
    file.write("\nThis line is appended.")
    file.close()

# delete file
# if os.path.exists(PATH):
#     os.remove(PATH)

content = "\n Appending a new line."
def append_file(content):
    with open(PATH, "a") as file:
        file.write(content)