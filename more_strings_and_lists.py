#The Python string method isupper() returns True if a string consists of only uppercase characters.
#Please use the isupper method to write a function named no_shouting, which takes a list of strings as an argument. 
#The function returns a new list, containing only those items from the original which do not consist of solely uppercase characters.

def noShouting(listOfStrings):
    newList = []
    for i in range(len(listOfStrings)):
        if not listOfStrings[i].isupper():
             newList.append(listOfStrings[i])
    return newList 


testList = testList = ["HELLO", "Hello", "python", "WORLD", "PyThOn", "GOODBYE", "coding"]
print(noShouting(testList))