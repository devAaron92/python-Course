#Please write a function named double_items(numbers: list), which takes a list of integers as its argument.
#The function should return a new list, which contains all values from the original list doubled. 
#The function should not change the original list.


def doubleItems(numbers:list):
    newList = []
    
    for i in range(len(numbers)):
        newList.append(numbers[i])
        newList[i] *= 2
        
    return newList