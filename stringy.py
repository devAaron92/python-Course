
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


def triangle(width):
     var = 1
     while var <= width and var >= 0:
          line(var,"?")
          var += 1
        
               

triangle(10)