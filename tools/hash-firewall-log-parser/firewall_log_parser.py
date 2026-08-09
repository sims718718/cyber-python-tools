"""
Firewall log parser.

Scans a Red Hat firewall/system log line by line and reports every unique
field containing the substring "worm" (case-insensitive), a quick way to
spot worm-related entries in a log dump.

Author: Raven Sims
"""

uniqueWorms = set()

# Opening redhat.txt to find the string worm in each line
with open("redhat.txt", 'r') as logFile:
    for eachLine in logFile:
        lineSplit = eachLine.split()
        for eachField in lineSplit:
            if 'worm' in eachField.lower():
                uniqueWorms.add(eachField)


# Sorting the set and printing each unique value
print("Each unique instance of worm in redhat.txt: \n")
setSorted = sorted(uniqueWorms)
for eachWord in uniqueWorms:
    print(eachWord)

print("\n\nScript End")
