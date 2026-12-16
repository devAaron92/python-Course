#Please write a program which first asks the user for the number of items to be added. 
#Then the program should ask for the given number of values, one by one, 
#and add them to a list in the order they were typed in. Finally, the list is printed out.
myList = []
numbersToBeAdded = int(input("How many numbers to add : "))
for i in range(numbersToBeAdded):
   addedNumer = int(input("Tell me numbers you want to add to a list: "))
   myList.append(addedNumer)

print(myList)