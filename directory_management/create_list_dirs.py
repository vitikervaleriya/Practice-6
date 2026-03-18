import os

os.makedirs("folder1/subfolder")
os.makedirs("folder2")

with open("folder1/file1.txt", "w") as f:
    f.write("Hello")

with open("folder1/file2.py", "w") as f:
    f.write("print('Hi')")

print("Content of folder1:", os.listdir("folder1"))

txt_files = [f for f in os.listdir("folder1") if f.endswith(".txt")]
print("TXT files:", txt_files)