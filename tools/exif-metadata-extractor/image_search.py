'''
Image search: lists a directory's image files with basic PIL metadata
(format, dimensions, type) in a PrettyTable sorted by file size.

Author: Raven Sims
'''

import os
from prettytable import PrettyTable
from PIL import Image


tbl = PrettyTable(['FilePath', 'FileSize', 'Ext', 'Format', 'Width', 'Height', 'Type'])

resultString = ""

dirPath = input("Enter a directory: ")
if not os.path.isdir(dirPath):
    print("Invalid Dirctory....please try again")

else:

    fileList = os.listdir(dirPath)
    for eachFile in fileList:
        filePath = os.path.join(dirPath, eachFile)
        if os.path.isfile(filePath):
            fileSize = os.path.getsize(filePath)
            ext = os.path.splitext(filePath)[1]  # Splitting off last part

            try:

                with Image.open(filePath) as im:
                    imStatus = 'YES'
                    imFormat = im.format
                    imType = im.mode
                    imWidth, imHeight = im._size
                tbl.add_row([filePath, fileSize, ext, imFormat, imWidth, imHeight, imType])

            except:
                print('Unable to process file:', filePath)

        tbl.align = "l"
        resultString = tbl.get_string(sortby="FileSize", reversesort=True)
print(resultString)


print("\n Script End")
