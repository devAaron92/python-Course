#Please write a function named formatted, which takes a list of floating point numbers as its argument. 
#The function returns a new list, which contains each element of the original list in string format, rounded to two decimal points. 
#The order of the items in the list should remain unchanged.

#Hint: use f-strings to format the floating point numbers into suitable strings.

def formatted(floats):
    newList = []
    for i in floats:

        newList.append((f"{i:.2f}"))
    
    return newList

print(formatted([.345343,.5746768,.474747]))