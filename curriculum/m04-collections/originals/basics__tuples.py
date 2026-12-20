def multiple():
    return 3,4
print(multiple())

things = "pen","kolom","etc"
print(things)
print(type(things))
print(things[0])
print(things[0:2])

# we cannot change or assing values in touples
# things[0]="car"
# print(things)

print(len(things))

# we cannot change the value of touple but we can change in the touple list contain values like this
mega=([2,3,5],[5,6,9])
print(mega)
mega[0][0]=123
print(mega)