#Please write a function named most_common_character, which takes a string argument. 
##The function returns the character which has the most occurrences within the string. 
#If there are many characters with equally many occurrences, the one which appears first in the string should be returned.

def mostCommonCharacter(stringy):
    highestCount = 0
    highestIndex = 0
    for i in range(len(stringy)):
        if stringy.count(stringy[i]) > highestCount:
            highestCount = stringy.count(stringy[i])
            highestIndex = i
            
    return stringy[highestIndex]
    
print(mostCommonCharacter("deez nuts"))
       
    
#find where the index of the highest count is
