'''
EXIF GPS mapper: extracts GPS coordinates and basic EXIF data (timestamp,
make, model) from JPEG files in a directory, prints the results in a
PrettyTable, and exports them to a CSV file.

Author: Raven Sims
'''

import os                       # Python Standard Library : Operating System Methods
import sys                      # Python Standard Library : System Methods
from datetime import datetime   # Python Standard Libary datetime method from Standard Library
import csv

# import the Python Image Library
# along with TAGS and GPS related TAGS
# Note you must install the PILLOW Module
# pip install PILLOW

from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


# import the prettytable library
from prettytable import PrettyTable

def ExtractGPSDictionary(fileName):
    ''' Function to Extract GPS Dictionary '''
    try:
        pilImage = Image.open(fileName)
        exifData = pilImage._getexif()

    except Exception:
        # If exception occurs from PIL processing
        # Report the
        return None, None

    # Interate through the exifData
    # Searching for GPS Tags

    imageTimeStamp = "NA"
    cameraModel = "NA"
    cameraMake = "NA"
    gpsData = False

    gpsDictionary = {}

    if exifData:

        for tag, theValue in exifData.items():

            # obtain the tag
            tagValue = TAGS.get(tag, tag)
            #print(tagValue)
            # Collect basic image data if available

            if tagValue == 'DateTimeOriginal':
                imageTimeStamp = exifData.get(tag).strip()

            if tagValue == "Make":
                cameraMake = exifData.get(tag).strip()

            if tagValue == 'Model':
                cameraModel = exifData.get(tag).strip()

            # check the tag for GPS
            if tagValue == "GPSInfo":

                gpsData = True;

                # Found it !
                # Now create a Dictionary to hold the GPS Data

                # Loop through the GPS Information
                for curTag in theValue:
                    gpsTag = GPSTAGS.get(curTag, curTag)
                    gpsDictionary[gpsTag] = theValue[curTag]

        basicExifData = [imageTimeStamp, cameraMake, cameraModel]

        return gpsDictionary, basicExifData

    else:
        return None, None

# End ExtractGPSDictionary ============================


def ExtractLatLon(gps):
    ''' Function to Extract Lattitude and Longitude Values '''

    # to perform the calcuation we need at least
    # lat, lon, latRef and lonRef

    try:
        latitude     = gps["GPSLatitude"]
        latitudeRef  = gps["GPSLatitudeRef"]
        longitude    = gps["GPSLongitude"]
        longitudeRef = gps["GPSLongitudeRef"]

        lat, lon = ConvertToDegreesV1(latitude, latitudeRef, longitude, longitudeRef)

        gpsCoor = {"Lat": lat, "LatRef":latitudeRef, "Lon": lon, "LonRef": longitudeRef}

        return gpsCoor

    except Exception as err:
        return None

# End Extract Lat Lon ==============================================


def ConvertToDegreesV1(lat, latRef, lon, lonRef):

    degrees = lat[0]
    minutes = lat[1]
    seconds = lat[2]
    latDecimal = float ( (degrees +(minutes/60) + (seconds)/(60*60) ) )
    if latRef == 'S':
        latDecimal = latDecimal*-1.0

    degrees = lon[0]
    minutes = lon[1]
    seconds = lon[2]
    lonDecimal = float ( (degrees +(minutes/60) + (seconds)/(60*60) ) )

    if latRef == 'W':
        lonDecimal = lonDecimal*-1.0

    return(latDecimal, lonDecimal)


''' MAIN PROGRAM ENTRY SECTION '''

if __name__ == "__main__":
    '''
    pyExif Main Entry Point
    '''
    print("\nExtract EXIF Data from JPEG Files")

    print("Script Started", str(datetime.now()))
    print()

    ''' PROCESS EACH JPEG FILE SECTION '''
    # MY CODE ENTERED HERE
    resultTable = PrettyTable(['File-Name', 'Lat','Lon', 'TimeStamp', 'Make', 'Model'])
    latLonList = []
    csvRows = []
    DIR = input("Please enter a firectory path: ")
    fileList = os.listdir(DIR)
    for eachFile in fileList:
        targetFile = os.path.join(DIR, eachFile)


        if os.path.isfile(targetFile):
            gpsDictionary, exifList = ExtractGPSDictionary(targetFile)

            if exifList:
                TS = exifList[0]
                MAKE = exifList[1]
                MODEL = exifList[2]
            else:
                TS = 'NA'
                MAKE = 'NA'
                MODEL = 'NA'

            print("Photo Details")
            print("-------------")
            print("Filename: ", targetFile)
            print("TimeStamp:    ", TS)
            print("Camera Make:  ", MAKE)
            print("Camera Model: ", MODEL)

            if (gpsDictionary != None):

                # Obtain the Lat Lon values from the gpsDictionary
                # Converted to degrees
                # The return value is a dictionary key value pairs

                dCoor = ExtractLatLon(gpsDictionary)

                print("\nGeo-Location Data")
                print("-----------------")

                if dCoor:
                    lat = dCoor.get("Lat")
                    latRef = dCoor.get("LatRef")
                    lon = dCoor.get("Lon")
                    lonRef = dCoor.get("LonRef")


                    if ( lat and lon and latRef and lonRef):
                        print("Lattitude: ", '{:4.4f}'.format(lat))
                        print("Longitude: ", '{:4.4f}'.format(lon))

                    else:
                        print("WARNING No GPS EXIF Data")
                        lat = ''
                        lon = ''
                else:
                    print("WARNING No GPS EXIF Data")
                    lat = ''
                    lon = ''
            else:
                print("WARNING", " not a valid file", targetFile)
                lat = ''
                lon = ''
        # Create Result Table Display using PrettyTable
        ''' GENERATE RESULTS TABLE SECTION'''
        resultTable.add_row([ targetFile, lat, lon, TS, MAKE, MODEL])
        csvRows.append([targetFile, lat, lon, TS, MAKE, MODEL])
        ''' Result Table Heading'''



print(resultTable)

''' CSV EXPORT SECTION '''
if len(sys.argv) > 2:
    csvPath = sys.argv[2]
else:
    csvPath = input("Enter a path for the CSV output (default: exif_results.csv): ")
    if not csvPath:
        csvPath = "exif_results.csv"

with open(csvPath, 'w', newline='') as csvFile:
    csvWriter = csv.writer(csvFile)
    csvWriter.writerow(['File', 'Lat', 'Lon', 'TimeStamp', 'Make', 'Model'])
    csvWriter.writerows(csvRows)

print("\nCSV results written to:", csvPath)
