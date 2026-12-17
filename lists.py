#Please write a program which asks the user to type in values and adds them to a list. 
#After each addition, the list is printed out in two different ways:
#The program exits when the user types in 0

myList = []
myList2 = []
while True:
    numberToBeAdded = int(input("Please give me a value: "))
    if numberToBeAdded == 0:
        break
    myList.append(numberToBeAdded)
    print(myList)
    myList2 = myList.copy()
    myList2.sort()
    print(myList2)