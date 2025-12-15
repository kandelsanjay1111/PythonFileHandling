import os

#directory traversing

current = os.getcwd()
print("Current Directory:", current)

dir_list = os.listdir(current)
print("Directory List:", dir_list)

if(not os.path.exists("sample_text")):
    os.mkdir("sample_text")
    print("Created Directory: sample_text")
    
# create text files in the new directory
for i in range(30):
    with open(f"sample_text/file_{i}.txt", "w+") as f:
        # os.rename(f"sample_text/file_{i}.txt", f"sample_text/file_{i}-{i+1}.txt")
        f.write(f"This is file number {i}\n")
        print(f.name)

os.chdir("test_dir")
print("Changed Directory to:", os.getcwd())