"""
Extracts printable ASCII strings from a binary memory dump.

Searches for strings of 5-12 ASCII characters within binary files,
counts occurrences, and displays results in a sorted table.

Author: Raven Sims
"""

from prettytable import PrettyTable
import re

# Regex pattern for 5-12 character strings
wordPatt = re.compile(b'[a-zA-Z]{5,12}')

wordDict = {}
chunkCnt = 1
CHUNK_SIZE = 1024


# Take input of a file from user
testFile = input("Please enter a file from this directory: ")

# Code searching through file
with open(testFile, 'rb') as binaryFile:
    while True:
        chunk = binaryFile.read(CHUNK_SIZE)
        if chunk:
            words = wordPatt.findall(chunk)
            for eachWord in words:
                try:
                    value = wordDict[eachWord]
                    value += 1
                    wordDict[eachWord] = value
                except:
                    wordDict[eachWord] = 1

        else:
            break

# Creating prettytable
wordTable = PrettyTable(["Occurences", "Strings"])

for key, value in wordDict.items():
    wordTable.add_row([value, key.decode("ascii", "ignore")])

print('\nStrings found within:', testFile)
print("\n")
wordTable.align = "l"
resultWordTable = wordTable.get_string(sortby="Occurences", reversesort=True)
print(resultWordTable)


print("Script Ended")
