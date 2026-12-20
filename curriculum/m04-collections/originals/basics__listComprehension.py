numbers = [5,10,15,12,35,1,5,56,8,1,23,5]

# oddNums = [num for num in numbers]
oddNums = [num for num in numbers if num % 2 == 1 if num % 5 ==0]
print(oddNums)

players = ['sakib','mushfiq','mustta']
ages=[37,38,32]
for player in players:
    print("player name: ",player)
    for age in ages:
        print("age: ",age)


# ageCombination = [player for player in players]
# ageCombination = [(player, age) for player in players for age in ages] # makes touple if we use ()
ageCombination = [[player, age] for player in players for age in ages]
print(ageCombination)