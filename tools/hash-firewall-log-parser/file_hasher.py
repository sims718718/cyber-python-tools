"""
File hasher.

Walks a directory tree (recursively) and computes the MD5 hash of every
file found, printing a full-path -> hash mapping.

Usage:
    python file_hasher.py [directory]

If no directory is given, the current working directory is used.

Author: Raven Sims
"""

# Importing libraries
import os
import sys
import hashlib

# Defining variables
directory = sys.argv[1] if len(sys.argv) > 1 else "."

fileList = []
fileHashes = {}

for root, dirs, files in os.walk(directory):

    # Walk the path from top to bottom.
    # For each file obtain the filename
    for fileName in files:
        path = os.path.join(root, fileName)
        fullPath = os.path.abspath(path)

        # Trying to open the file for hashing
        try:

            with open(path, "rb") as theFile:
                hashObj = hashlib.md5()
                for chunk in iter(lambda: theFile.read(8192), b""):
                    hashObj.update(chunk)
                fileHashes[fullPath] = hashObj.hexdigest()
        except:
            print(fileName, "Unable to process")


# Printing out the dictionary
print("The files full path and it's hash value")
for keyValue in fileHashes:
    print(keyValue, fileHashes[keyValue])


print("\n\nScript End")
