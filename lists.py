#Please write a program which asks the user for words. 
#If the user types in a word for the second time, 
#the program should print out the number of different words typed in, and exit.

#create a lisy
#ask the user for a word
#add the word to a list
#if the word in a lsit appears twice :
# print the words in a lsit and exit

myList = []

while True:
    newWord = input("Please enter a word: ")
    if newWord in myList:
     print(myList)
     break
    else:
        myList.append(newWord)
