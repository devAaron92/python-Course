#Please write three functions: first_word, second_word and last_word. Each function takes a string argument.
#As their names imply, the functions return either the first, the second or the last word in the sentence they receive as their string argument.
#In each case you may assume the argument string contains at least two separate words, and all words are separated by exactly one space character. 
#There will be no spaces in the beginning or at the end of the argument strings.

def firstWord(stringy):
    index = 0
    while True:
       if stringy[index] == " ":
        return stringy[0:(index)]
       index += 1
print(firstWord("Hello World"))

def secondWord(stringy):
    index = 0
    while True:
       if stringy[index] == " ":
        return stringy[index + 1:(-1)]
       index += 1
print(secondWord("Hello World"))

#def lastWord(stringy):