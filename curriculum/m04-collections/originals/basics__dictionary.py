numbers = [12,56,98,78,56,12,26,98]
person1 = ["jawad jisan","dhanmondi",22,"student"]
# key value pair
# dictionary
# orject
# hash table
# overlap with set
# mutable
person = {"name":"Jawad Jisan","address":"dhanmondi", "age":22}
print(person)
print(person["name"])
print(person.keys())
print(person.values())
person["language"] = "python"
print(person)
del person["age"]
print(person)

# special dictionary looping
for key,valuye in person.items():
    print(key,valuye)


# if we want to get the index when looping we can use enumerate
for i,num in enumerate(numbers):
    print(i,num)