"""
Simple String Search tool.

Demonstrates string analysis operations: lowercase conversion, character count,
word count, sorted word list, and keyword occurrence counting.

Author: Raven Sims
"""

# Script Constants
excerpt = " Another one got caught today, it's all over the papers. Teenager\
                Arrested in Computer Crime Scandal, Hacker Arrested after Bank Tampering\
                Damn kids.  They're all alike"


# Script Functions

def StringLowerCase(enteredString):
    """Convert string to lowercase and print."""
    lowerString = enteredString.lower()
    print("The lowercase of the excerpt string: ")
    print(lowerString)


def CountofCharacters(enteredString):
    """Count and print the number of characters in the string."""
    print('\n--------------------')
    characterCount = len(excerpt)
    print("The number of characters in the string: " + str(characterCount))


def CountOfWords(enteredString):
    """Count and print the number of words in the string."""
    print('\n--------------------')
    wordCount = len(excerpt.split())
    print("The number of words in the string: " + str(wordCount))


def SortofString(enteredString):
    """Split and sort the string, then print the sorted word list."""
    print('\n--------------------')
    splitString = excerpt.split()
    splitString.sort()
    print("The sorted string: ")
    print(splitString)


def OccurenceOfWords(enteredString):
    """Count and print occurrences of specific words."""
    print('\n--------------------')
    print("Below are the number of occurenaces of the strings scandal, arrested, er, good, and tomorrow: ")
    # Making the string entered lowercase for easier searching
    lowerString = enteredString.lower()
    wordList = ["scandal", "arrested", "er", "good", "tomorrow"]
    for word in wordList:
        count = lowerString.count(word)
        print(word + " occurs " + str(count) + " times ")


# Main Script Starts Here

StringLowerCase(excerpt)
CountofCharacters(excerpt)
CountOfWords(excerpt)
SortofString(excerpt)
OccurenceOfWords(excerpt)

print("\n\nScript End")
