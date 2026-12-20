#Please write a function named no_vowels, which takes a string argument. 
#The function returns a new string, which should be the same as the original but with all vowels removed.
#You can assume the string will contain only characters from the lowercase English alphabet a...z.

def noVowels(stringy):
    newStringy = ""
    for i in range(len(stringy)):
        if stringy[i] not in "aeiou":
            newStringy += stringy[i]
    return newStringy

print(noVowels("deez nuts"))