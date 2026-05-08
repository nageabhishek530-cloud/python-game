friends = ["abhii","graphes",25,50.66,"raj"]
print(friends)
friends.append("dev")
print(friends)


l1 = [1,3, 2, 4]
l1.sort()
print(l1)
l1.insert(4, 1111)
print(l1)
l1.pop(3)
print(l1)



numbers = [2,3,2,2,2,3,4,5,6,7,8,8]

uniques = []
for number in numbers:
    if number not in uniques:
        uniques.append(number)
print(uniques)
