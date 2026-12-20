#Please write a function named most_common_character, which takes a string argument. 
##The function returns the character which has the most occurrences within the string. 
#If there are many characters with equally many occurrences, the one which appears first in the string should be returned.

def mostCommonCharacter(stringy):
    highestCount = 0
    for i in range(len(stringy)):
        if stringy.count[i] > highestCount:
            highestCount = stringy.count(i)
            print(f[stringy[i]])
    return highestCount
    

       
    
    
