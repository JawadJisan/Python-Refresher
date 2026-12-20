# Try stdin lines like:  abc, 150, 42
while True:
    text = input("Your age: ")
    if text.isdigit() and int(text) <= 120:
        age = int(text)
        break
    print("Please enter a whole number from 0 to 120.")

print(f"Thanks! Next year you'll be {age + 1}.")
