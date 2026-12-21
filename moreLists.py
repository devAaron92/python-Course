#ease write a function named count_matching_elements(my_matrix: list, element: int), 
#which takes a two-dimensional array of integers and a single integer value as its arguments. 
#The function then counts how many elements within the matrix match the argument value.
#An example of how the function should work:

def matchingElements(arrayList,inty):
    counter = 0
    for i in range(len(arrayList)):
    
        for j in range(len(arrayList[i])):
            if arrayList[i][j] == inty:
                counter += 1
                