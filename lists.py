#Please write a function named length which takes a list as its argument and returns the length of the list.

#Please write a program which asks the user for a positive integer N. 
#The program then prints out all numbers between -N and N inclusive, 
#but leaves out the number 0. Each number should be printed on a separate line.

positiveInt = int(input("Give me a positive int: "))

for i in range(-4,5,1):
    if i != 0:
        print(i)