#Please write a program which asks the user to choose between addition and removal. 
#Depending on the choice, the program adds an item to or removes an item from the end of a list. 
#The item that is added must always be one greater than the last item in the list. 
#The first item to be added must be 1.
#The list is printed out in the beginning and after each operation. Have a look at the example execution below:

myList = []



while True:
    additionOrRemoval = input("Do you want addition or removal?: ")
   
    if additionOrRemoval == "d":
        toBeAdded = 0
        toBeAdded += 1
        myList.append(toBeAdded)
        print(myList)
    if len(myList) == 0:
         break
    elif: 
           toBeRemoved = 0
           myList.remove(toBeRemoved)