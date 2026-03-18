import shutil
import os

shutil.copy("data.txt", "backup.txt")
print("The file is copied")

if os.path.exists("backup.txt"):
    print("Backup exists")

os.remove("backup.txt")
print("Backup deleted")