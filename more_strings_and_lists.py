#Given a list of integers, let's decide that two consecutive items in the list are neighbours if their difference is 1. 
#So, items 1 and 2 would be neighbours, and so would items 56 and 55.
#Please write a function named longest_series_of_neighbours, which looks for the longest series of neighbours within the list, and returns its length.
#For example, in the list [1, 2, 5, 4, 3, 4] the longest list of neighbours would be [5, 4, 3, 4], with a length of 4.

#check if next item in the list is 1 a part
#count every instance of neighbor
#hold it in a variable 

def longestNeighbor(listOfNumbers):
    seriesCount = 0
    longestSeries = 0
    for i in range(len(listOfNumbers)):
        if listOfNumbers[i+1] - listOfNumbers[i] == 1:
         seriesCount += 1
        else: seriesCount = 1