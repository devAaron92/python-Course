#Please write a function named everything_reversed, which takes a list of strings as its argument. 
#The function returns a new list with all of the items on the original list reversed. Also the order of items should be reversed on the new list.
#An example of how the function should work:

def reverseString(listOfStrings):
    listOfNewStrings = []
    reversedString = ''

    for i in range(len(listOfStrings)-1, -1, -1):
     listOfNewStrings.append(listOfStrings[i])
     reversedString = listOfStrings[i]
     for j in range(len(reversedString)-1,-1,-1):
        
     

print(reverseString(['apple', 'banana', 'computer', 'python', 'electronics', 'keyboard', 'monitor']))


#reversedString = ("Happy happy birthday!")

#or i in range(len(reversedString)-1,-1,-1):
 #   print(reversedString[i])