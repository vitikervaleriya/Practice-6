with open("data.txt", "w") as f:
    f.write("This is a test file\n")

with open("data.txt", "a") as f:
    f.write("Hello!\n")
    f.write("Happy Nayriz holiday!\n")

print("The file has been created, and the data has been successfully written!")