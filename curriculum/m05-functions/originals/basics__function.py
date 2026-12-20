# def (define)
# def (defination of function)
def doubleIt(num):
    print(num)

doubleIt(50)

# args
# def allSum(*numbers):
#     print(numbers)
#     for num in numbers:
#         print(num)
#     return numbers

# total = allSum(45,45,50)
# print("all sum: ",total)
def allSum(num1, num2, *numbers):
    print(numbers)
    for num in numbers:
        print(num)
    return numbers

total = allSum(45,45,50)
print("all sum: ",total)


def fullName(first,last):
    name = f'{first} {last}'
    return name
name = fullName("Jawad","Jisan")
print(name)

name2 = fullName(last="Jawad",first="Jisan")
print(name2)

def famousName(first,last,title, additional):
    name= f"{first} {last}  {title}"
    return name

name3 = famousName(first="Nusrat",last="Maisha",title="House Wife",additional="Lives in UK")
print(name3)
# def famous (**kargs)
def famousName1(first,last, **additional):
    name= f"{first} {last}"
    print(additional)
    print(additional['title'])
    for key, value in additional.items():
        print(key,value)
    return name

name3 = famousName1(first="Nusrat",last="Maisha",title="House Wife",additional="Lives in UK")
print(name3)

# def funcationName(num1,num2,*args,**kargs)

# return multiple items. it returns like touple
def aLot(num1,num2):
    sum= num1+num2
    mul= num1*num2
    return sum,mul
everything=aLot(5,10)
print(everything)