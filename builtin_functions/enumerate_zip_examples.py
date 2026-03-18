names = ["Asel", "Damir", "Askar"]
ages = [17, 20, 18]


print("Using enumerate:")
for i, name in enumerate(names):
    print(i, name)

print("\nUsing zip:")
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

x = "123"
y = 456

print("\nType checking and conversions:")
print(type(x), type(y))      
print(int(x) + y)            
print(str(y) + x)             