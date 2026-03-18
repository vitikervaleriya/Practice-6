import shutil
import os

shutil.copy("folder1/file1.txt", "folder2/file1_copy.txt")
print("The file was copied to a folder2")

shutil.move("folder1/file2.py", "folder2/file2.py")
print("The file has been moved to folder2")

print("folder1:", os.listdir("folder1"))
print("folder2:", os.listdir("folder2"))