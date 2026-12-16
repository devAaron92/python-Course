
def line(number,stringy):
    if stringy == "":
            print('*' * number)
    else:
        firstChar = stringy[0]
        print(firstChar * number)
    


#Please write a function named square_of_hashes, which draws a square of hash characters. 
#The function takes one argument, which determines the length of the side of the square.
#The function should call the function line from the exercise above for the actual printing out. 
#Copy your solution to that exercise above the code for this exercise. Please don't change anything in the line function.
#Some examples:

def squareOfhashes(length):
    var = length
    while var <= length and var > 0:
        var -= 1
        line(length,"#")
        

squareOfhashes(5)