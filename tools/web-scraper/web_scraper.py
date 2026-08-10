"""Web scraper tool to extract title, URLs, and images from a target webpage.

Author: Raven Sims
"""

import sys
import requests
import os
from bs4 import BeautifulSoup


def ScrapeImage(webPage, url, base):
    """Extract and download images from the webpage."""
    print("[+]Extracting Images from: ", url)
    print("[+]Please Wait")

    images = webPage.findAll('img')  # Find the image tags

    for eachImage in images:      # Process and display each image
        try:
            imgURL = eachImage['src']
            print("Processing Image:", imgURL)
            if imgURL[0:4] != 'http':       # If URL path is relative
                imgURL = base+imgURL         # try prepending the base url

            response = requests.get(imgURL)                 # Get the image from the URL
            imageName = os.path.basename(imgURL)

            imgOutputPath = IMG_SAVE+imageName

            with open(imgOutputPath, 'wb') as outFile:
                outFile.write(response.content)

            # Save the image
            print("  >> Saved Image:", imgOutputPath)
        except Exception as err:
            print(imgURL, err)
            continue

def ScrapeTitle(webPage, url):
    """Extract the page title."""
    print("[+]Finding title of website: ", url )
    try:

        for title in webPage.find_all('title'):  #finding title tags in webpage
            print(title.get_text())

    except Exception as err:
        print("Could not find title", err)



def ScrapeUrls(webPage, url):
    """Extract all URLs/links from the webpage."""
    try:

        print("[+]Urls/Links from website: ", url)
        for tag in webPage.find_all('a'):   #Finding all the <a tags, in html usually hold links
            if tag.get('href') == None:     #if <a tag is empty exclude from results
                continue
            else:
                print(tag.get('href'))

    except Exception as err:
        print(tag, err)


if __name__ == '__main__':
    # Get URL from command-line argument or prompt user
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter the target URL: ")

    base = url
    IMG_SAVE = "./IMAGES/"  # Directory to store images

    # Create the directory if necessary
    if not os.path.exists(IMG_SAVE):
        os.makedirs(IMG_SAVE)

    print("\n")
    print("Script: WebScraper")
    print("Version 1.0")
    print("Author: Raven Sims")
    print("\n")

    page = requests.get(url)       # retrieve a page from your favorite website
    soup = BeautifulSoup(page.text, 'html.parser')  # convert the page into soup


    #Calling Functions
    print('---------------------------------------------')
    ScrapeImage(soup, url, base)
    print('\n')
    print('---------------------------------------------')
    ScrapeTitle(soup, url)
    print('\n')
    print('---------------------------------------------')
    ScrapeUrls(soup, url)

    print('\n\nScript Complete')
