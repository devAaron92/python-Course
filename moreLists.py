#Please write a function named column_correct(sudoku: list, column_no: int), 
#hich takes a two-dimensional array representing a sudoku grid, 
#and an integer referring to a single column, as its arguments. Columns are indexed from 0.
#the function should return True or False, depending on whether the column is filled in correctly, 
# that is, whether it contains each of the numbers 1 to 9 at most once.

def column_correct(sudoku: list, column_no: int):
    for i in range(len(sudoku)):
        number = 
        for j in range(len(sudoku)):
            if i != j:
                if sudoku[i][column_no] ==  sudoku[j][column_no]:
return False