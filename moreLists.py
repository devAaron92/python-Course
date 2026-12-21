#Please write a function named row_correct(sudoku: list, row_no: int), 
#which takes a two-dimensional array representing a sudoku grid, 
#and an integer referring to a single row, as its arguments. Rows are indexed from 0.
#The function should return True or False, depending on whether the row is filled in correctly 
#that is, whether it contains each of the numbers 1 to 9 at most once.

#def rowCorrect(suokuGrid,row_no): 
   # row = suokuGrid[row_no]
    #for i in range(len(row)):
       # for j in range(len(row)):

numbers = [10, 20, 30]

#for i in range(len(numbers)):
    #print(numbers[i])
    #for j in range(len(numbers)): 
        #print(numbers[j])

for i in range(len(numbers)):
    for j in range(len(numbers)):
        print(numbers[i], numbers[j])
