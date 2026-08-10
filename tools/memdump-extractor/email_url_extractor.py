"""
Extracts email addresses and URLs from a binary memory dump.

Uses regex patterns to find email addresses and URLs within binary files,
counts occurrences, and displays results in sorted tables.

Author: Raven Sims
"""

import sys
import re
from prettytable import PrettyTable

# File Chunk Size
CHUNK_SIZE = 1024

# Regular expressions
ePatt = re.compile(rb'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,3}')
uPatt = re.compile(rb'\w+:\/\/[\w@][\w.:@]+\/?[\w.\.?=%&=\-@$,]*')

# Create empty dictionaries
emailDict = {}
urlDict = {}

# Get filename from command line or use default
filename = sys.argv[1] if len(sys.argv) > 1 else 'memdump.bin'

# Read in the binary file
with open(filename, 'rb') as binaryFile:
    while True:
        chunk = binaryFile.read(CHUNK_SIZE)
        if chunk:
            emails = ePatt.findall(chunk)
            urls = uPatt.findall(chunk)
            for eachEmail in emails:
                try:
                    value = emailDict[eachEmail]
                    value += 1
                    emailDict[eachEmail] = value
                except:
                    emailDict[eachEmail] = 1

            for eachUrl in urls:
                try:
                    value = urlDict[eachUrl]
                    value += 1
                    urlDict[eachUrl] = value
                except:
                    urlDict[eachUrl] = 1
        else:
            break

# Creating Tables
emailTable = PrettyTable(['Occurences', 'Email Addresses'])
urlTable = PrettyTable(['Occurences', 'Urls'])

# Sorting and printing Email Table
for emailKey, emailValue in emailDict.items():
    emailTable.add_row([emailValue, emailKey.decode("ascii", "ignore")])

print("Emails: Sorted by occurance")
emailTable.align = "l"
resultEmailTable = emailTable.get_string(sortby="Occurences")
print(resultEmailTable)


# Sorting and printing URL Table
for urlKey, urlValue in urlDict.items():
    urlTable.add_row([urlValue, urlKey.decode("ascii", "ignore")])

print("URLs: Sorted by Occurence")
urlTable.align = "l"
resultUrlTable = urlTable.get_string(sortby="Occurences", reversesort=True)
print(resultUrlTable)

print("\n Script End")
