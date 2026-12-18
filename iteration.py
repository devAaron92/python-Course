#Please write a function named list_of_stars, which takes a list of integers as its argument. 
#The function should print out lines of star characters. 
#The numbers in the list specify how many stars each line should contain.


def listOfStars(myIntegers):
    
    for i in myIntegers: 
        print(i * "*")


listOfStars([1,2,4,6,3,7])