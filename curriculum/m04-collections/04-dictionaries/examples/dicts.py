person = {"name": "Jawad", "address": "Dhanmondi", "age": 22}
print(person["name"], person.get("email"), person.get("email", "-"))

person["language"] = "python"
del person["age"]
print(person)

for key, value in person.items():
    print(f"{key:>10}: {value}")

defaults = {"theme": "light", "font": 14}
user = {"font": 18}
print(defaults | user)            # right side wins

print("age" in person, list(person.keys()))
