"""
LSB Steganography tool.

Hides information into an image using Least Significant Bit (LSB) steganography.
Encodes up to 8 predefined 3-bit codebook messages into random pixels of a BMP image
by OR-ing bits into the RGB values.

Author: Raven Sims
"""

# Import Libraries
from PIL import Image               # pip install pillow
import random

# Script Constants

NAME    = "PYTHON Image Steganography"
VERSION = "VERSION 2.0 October 2021"
AUTHOR  = "Raven Sims"
DEBUG   = True
# Pixel tuple index
RED   = 0
GREEN = 1
BLUE  = 2

#Print Script Information
print(NAME)
print(VERSION)
print(AUTHOR)

#Obtain the Basic image information

imgInput = input("\nEnter a file to stego:")


# Displaying the messages to hide and their options
print("\nBelow is the Code Book that will be hide\n")
firstStr = '000'
print('[1]',firstStr, 'Dead Drop @')
secondStr = '001'
print('[2]',secondStr, 'Corner of Lexington Ave and E 48th Street')
thirdStr = '010'
print('[3]', thirdStr, 'Corner of Madison Ave and E 34th Street')
fourthStr = '011'
print('[4]', fourthStr, 'Drop Package in Potted Plant outside Wells Fargo')
fifthStr = '100'
print('[5]', fifthStr, 'Drop Package in Golf Garbage Can')
sixthStr = '101'
print('[6]', sixthStr, '12 PM Sharp')
seventhStr = '110'
print('[7]', seventhStr, '7 AM Sharp')
eigthStr = '111'
print('[8]', eigthStr, 'Abort if you see a Red Rose')

#Options for running the program
print('\n')
print('[0]', 'Execute Stego')
print('[?]', 'Prints your binary list')
print('[q]', 'Exits the program')

#Grabbing choice from user
choice = ''


stegList = []

while choice != "q":
    choice = input("Enter option for message to Stego:")
    if choice == '1':
        stegList.append(firstStr)
        #print(stegList)    for testing
    if choice == '2':
        stegList.append(secondStr)

    if choice == '3':
        stegList.append(thirdStr)

    if choice == '4':
        stegList.append(fourthStr)

    if choice == '5':
        stegList.append(fifthStr)

    if choice == '6':
        stegList.append(sixthStr)

    if choice == '7':
        stegList.append(seventhStr)

    if choice == '8':
        stegList.append(eigthStr)
    if choice == '?':
        print(stegList)

    if choice == '0':

        try:
            img       = Image.open(imgInput)

            pix = img.load()

            #Getting image size
            height, width = img.size
            print("\nStarting Image Size:", height, width)

            print("\nAlterned Pixels")


            for eachvalue in stegList:

                eachbit = list(eachvalue)


                row = random.randint(0, width)  # Row need a random number
                col = random.randint(0, height)  # Col need a random number

                # Read the Pixel
                pixel = pix[col, row]

                redPx = pixel[RED]      # Extract the RGB
                grnPx = pixel[GREEN]
                bluPx = pixel[BLUE]

                # Print the Current Value of the Pixel

                #print('---------------------')
                #print("\nOrginal Pixel")
                #print("COL ", col,"ROW", row)
                #print("RED: ", '{:08b}'.format(redPx))
                #print("GRN: ", '{:08b}'.format(grnPx))
                #print("BLU: ", '{:08b}'.format(bluPx))

                # Alter the Pixel RGB
                redPx = redPx | int(eachbit[0])
                grnPx = grnPx | int(eachbit[1])
                bluPx = bluPx | int(eachbit[2])

                # Print the New Value of the Pixel
                #print("\nAlterned Pixels")
                print("COL ", col,"ROW", row)
                #print("RED: ", '{:08b}'.format(redPx))
                #print("GRN: ", '{:08b}'.format(grnPx))
                #print("BLU: ", '{:08b}'.format(bluPx))

                # Update the pixel
                pixel = (redPx, grnPx, bluPx)

                # Save the changed Pixel in the pixel proper
                pix[col,row] = pixel

            # Save this as a new image
            newFilename = input("\nSpeficy Filename for output:")
            img.save(newFilename + ".bmp")


                #print("\nSingle Pixel Steganography Done")


        except Exception as err:
            print("Steg Failed: ", str(err))
            print("Ending Image Size:", height, width)

print("Ending Image Size:", height, width) # Disply ending image Size
print("\nScript End")
