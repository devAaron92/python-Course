
def line(number,stringy):
    if stringy == "":
            print('*' * number)
    else:
        firstChar = stringy[0]
        print(firstChar * number)
    


#Please write a function named square, which prints out a square of characters, and takes two arguments. 
#The first parameter specifies the length of the side of the square. The second parameter specifies the character used to draw the square.
#The function should call the function line from the exercise above for the actual printing out. 
#Copy your solution to that exercise above the code for this exercise. 
#Please don't change anything in the line function.

def sqaure(length,typeOfChar):
     var = length
     while var <= length and var > 0:
        var -= 1
        line(length,typeOfChar)

sqaure(50,"$")



##Please write a function named shape, which takes four arguments. 
#The first two parameters specify a triangle, as above, and the character used to draw it. 
#The first parameter also specifies the width of a rectangle, while the third parameter specifies its height. 
#The fourth parameter specifies the filler character of the rectangle. The function prints first the triangle, and then the rectangle below it.
#The function should call the function line from the exercise above for the actual printing out. 
#Copy your solution to that exercise above the code for this exercise. 
#Please don't change anything in the line function.

def shape(height,char1,width,char2):
     var = 1
     var2 = height
     while var <= width:
          line(var,char1)
          var +=1
     while var2 <= height and var2 > 0:
          var2 -= 1
          line(width,char2)
shape(5,"$",5,"&")