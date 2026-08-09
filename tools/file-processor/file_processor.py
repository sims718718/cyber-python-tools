'''
File processor: walks a directory and extracts file metadata.

Extracts and displays file system metadata including size, creation/modification
times, owner UID, and hex representation of file header (first 20 bytes).

Author: Raven Sims
'''

import os
import time
from binascii import hexlify


class FileProcessor:
    """Processes file metadata and header information."""

    def __init__(self, theFile):
        '''Variables and constants'''
        if os.path.exists(theFile):
            self.fileExist = True
        else:
            self.fileExist = False
        self.filePath = ''
        self.fileSize = ''
        self.createTime = ''
        self.owner = ''
        self.header = ''
        self.error = 'Class is not intializing'
        self.modifiedTime = ''
        self.hexheader = ''

    def GetFileHeader(self, filePath):
        '''Used to get the header and its hex value'''
        if os.path.isfile(filePath):
            if os.access(filePath, os.R_OK):
                with open(filePath, 'rb') as inFile:
                    header = inFile.read(20)
                    hexStr = hexlify(header)
                    self.header = hexStr
                    return self.header
            else:
                self.error = "Unable to access file"
        else:
            self.error = "No path to file"

    def PrintFileDetails(self, filePath):
        '''Prints out all the file constants'''
        if os.path.isfile(filePath):
            if os.access(filePath, os.R_OK):
                newHex = self.GetFileHeader(filePath)
                self.hexheader = newHex
                self.filePath = filePath
                stats = os.stat(self.filePath)
                self.fileSize = stats.st_size
                self.modifiedTime = time.ctime(stats.st_mtime)
                self.createTime = time.ctime(stats.st_ctime)
                self.owner = stats.st_uid
                self.lastErr = ''
                return True
            else:
                self.filePath = ''
                self.error = 'Invalid File Path or file'
                return False


if __name__ == '__main__':
    fileName = input("Enter the path to the file you want to process: ")

    print("\nProcessing File(s) ...\n")

    fileNamePath = os.listdir(fileName)
    for files in fileNamePath:
        fullPath = os.path.join(fileName, files)
        obj = FileProcessor(fullPath)
        if obj.fileExist:
            if obj.GetFileHeader(fullPath):
                if obj.PrintFileDetails(fullPath):
                    print('-----------------------------------------------')
                    print("FileName:               ", obj.filePath)
                    print("File Size:          ", '{:,}'.format(obj.fileSize), "Bytes")
                    print("File Created Time:  ", obj.createTime)
                    print("File Modified Time: ", obj.modifiedTime)
                    print("File owner UID: ", obj.owner)
                    print("File header in hex: ", obj.hexheader)
                else:
                    print("Error getting details: ", obj.error)
            else:
                print("File does not exist: ", obj.error)
        else:
            print("File Path error: ", obj.error)

    print("\n\nScript End")
