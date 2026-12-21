#In this exercise you will write a program for printing out grade statistics for a university course.

#The program asks the user for results from different students on the course. 

#These include exam points and numbers of exercises completed. The program then prints out statistics based on the results.

#Exam points are integers between 0 and 20. The number of exercises completed is an integer between 0 and 100.

#The program keeps asking for input until the user types in an empty line. 

#You may assume all lines contain valid input, which means that there are two integers on each line, or the line is empty.

#And example of how the data is typed in:

#When the user types in an empty line, the program prints out statistics. They are formulated as follows:

#The exercises completed are converted into exercise points, so that completing at least 10% of the exercises grants one point, 20% grants two points, and so forth. 

#Completing all 100 exercises grants 10 exercise points. The number of exercise points granted is an integer value, rounded down.

#There is also an exam cutoff threshold. If a student received less than 10 points from the exam, they automatically fail the course, regardless of their total number of points.

#With the example input from above the program would print out the following statistics:

#Floating point numbers should be printed out with one decimal precision.

#NB: this exercise doesn't ask you to write any specific functions, so you should not place any code within an if __name__ == "__main__" block. If any functionality in your program is e.g. in the main function, 
# you should include the code calling this function normally, 
# and not contain it in an if block like in the exercises which specify certain functions.

#Hint:

#The user input in this program consists of lines with two integer values:

#You have to first split the input line in two and then convert the sections into integers with the int function. 
#Splitting the input can be achieved in the same way as in the exercise First, second and last words, but there is a simpler way as well. 
#The string method split will chop the input up nicely. You will find more information by searching for python string split online.

while True:
   print("exam points and ecescies completed")
   examGradeAndPoints = examGradeAndPoints.split()
   examGrade = int(examGradeAndPoints[0])
   exercisePoints = int(examGradeAndPoints[1])
   exerciseScore = exercisePoints // 10
   userInput = input("")
   if userInput == " ":
      break
