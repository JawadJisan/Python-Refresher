# list, array, collection all are like same

# index   -6,-5,-4,-3,-2,-1                  
# index   0,1,2,3,4,5
number = [5,10,15,20,25,56]

print(number[3])
print(number[-1])

# list(start : end)
print(number[2:5])
# print(number[-1:-5]) not wroking

# list(start : end : step)
print(number[0:5:2])
print(number[5:0:-2])
print(number[:])
print(number[2:])
print(number[:2])
print(number[::-1]) # get reverse the full array (shaorcut to reverse a list)



list = [10,15,20,25,30,40]
print(list)
list.append(50)
print(list)
print(list.count(1)) # count the given item
list.insert(0,5)
print(list)
list.remove(5)
print(list)

if 500 in list:
    list.remove(500)
print(list)
print(list.pop())
# print(list.clear())

index = list.index(10)
print("index: ",index)