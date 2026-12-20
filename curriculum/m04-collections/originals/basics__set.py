# set: one king of unique items collection
# list --- []
# tuple --- ()
# set --- {} no duplicate
# we cannot set a value uisng index. cause set dosent maintain a specific order
# mutable and unique
numbers = [5,10,55,0,5,9,20,12,12]
numbersSet= set(numbers)

print(numbers)
print(numbersSet)

numbersSet.add(50)
print(numbersSet)

A = {1,3,5}
B={1,2,3,4,5}
print(A&B) #intersection
print(A|B) #union