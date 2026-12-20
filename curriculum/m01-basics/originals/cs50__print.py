name = input("What is your name? ")
print("Hello World!")
print(f"Hello, {name}!")

# capatilize the first letter of the name
name = name.capitalize()

print(name)

print(name.title())

newName = name.strip().title()


age = input("What is your age? ").strip().title()

age = age.capitalize()

# integer

age = int(age)

# float

age = float(age)