"""
Web scraper + NLTK analyzer capstone tool.

Crawls a target site starting from a given URL, follows same-site relative
links one level deep, and for each page extracts the title, images, phone
numbers, zip codes, and full page text. All scraped text is accumulated
across the crawl into OUTPUT/output.txt, which is then run through NLTK to
report vocabulary, nouns, and verbs found across the whole site.

Author: Raven Sims
"""

import sys
import requests
import os
import re
from bs4 import BeautifulSoup           # 3rd Party BeautifulSoup Library - pip install Beautifulsoup4
import nltk     # Import the Natural Language Toolkit
from nltk.corpus import PlaintextCorpusReader   # Import the PlainTextCorpusReader Module


def ScrapeImage(webPage):

    print("[+]Extracting Images from: ", eachUrl)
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

#Functions for gathering page title
def ScrapeTitle(webPage):

    print("[+]Finding title of webpage: ", eachUrl)
    try:

        for title in webPage.find_all('title'):  #finding title tags in webpage
            print(title.get_text())

    except Exception as err:
        print("Could not find title", err)


#Functions for gathering URLs
def ScrapeUrls(webPage):

    try:

        print("[+]Urls/Links from website: ", url)
        for tag in webPage.find_all('a'):   #Finding all the <a tags, in html usually hold links
            href = tag.get('href')
            if href == None:     #if <a tag is empty exclude from results
                continue
            if href.startswith("/"):
                site = url+href
                scrapedUrls.append(site)
                print(site)

    except Exception as err:
        print(tag, err)

#Functions to gather phone numbers
def ScrapePhone(webpage):

    try:
        phone = re.findall(r"(\d{3})[\s]?[-][\s]?(\d{3})[-](\d{3,4})", scrapedPage.text)

        phone = [' '.join(tups) for tups in phone]

        print("Possible Phone Numbers:",phone)
    except:
        pass
    try:
        phone = re.findall(r"(.\d.{3})[\s](\d{3})[\s](\d{3,4})", scrapedPage.text)

        phone = [' '.join(tups) for tups in phone]

        print("Possible Phone Numbers:",phone)

    except:
        print ('Phone number not found')
        phone = ''
        return phone

#Function to gather Zipcodes
def ScrapeZipCode(webpage):
    zipcode = re.findall("(\d{5})", scrapedPage.text)
    print("Possible zipcodes found:",zipcode)

#Functions to gather all the text from the page
def ScrapeText(webpage):
    text = webpage.find_all(text=True)
    output = ''
    blacklist = [
    '[document]',
    'noscript',
    'header',
    'html',
    'meta',
    'head',
    'input',
    'script',
    # there may be more elements you don't want, such as "style", etc.
]

    for t in text:
        if t.parent.name not in blacklist:
            output += '{} '.format(t)

    encodedOutput = output.encode("utf8") #Ensuring the output file is utf8 for nltk later
    # Append mode: each page's text is added after the previous page's,
    # rather than overwriting it. OUTPUT/output.txt is truncated once at
    # the start of the run (before the crawl loop) so a fresh run doesn't
    # inherit leftover content from a previous run.
    with open(OUT_SAVE+"output.txt", 'ab') as outFile:
        outFile.write(encodedOutput)

#Function using nltk to parse language in webpage
def printCorpusInfo(files):

    #print(output)
    Corpus = PlaintextCorpusReader(files, '.*')
    print ("Processing Files : ")
    print (Corpus.fileids())
    print ("Please wait ...")
    rawText = Corpus.raw()
    tokens = nltk.word_tokenize(rawText)
    TextCorpus = nltk.Text(tokens)


    wordSet = sorted(set(TextCorpus)) # creating a sorted list of unique word
    print("\nVocabulary listing:",wordSet)

    #Finding Verbs and nouns from webpage
    taggedWords = nltk.pos_tag(tokens)
    nounList= []
    verbList = []
    for word, tag in taggedWords:
        if tag == 'NN':
            nounList.append(word)
        if tag == "VB":
            verbList.append(word)
    print("\nNouns from Website",nounList)
    print("\nVerbs from Website",verbList)


if __name__ == '__main__':
    # Get URL from command-line argument or prompt user
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter the target URL: ")

    base = url
    IMG_SAVE = "./IMAGES/"  # Directory to store images
    OUT_SAVE = "./OUTPUT/"
    scrapedUrls = []

    print("\n")
    print("Script: WebScraper")
    print("Version 1.0")
    print("Author: Raven Sims")
    print("\n")

    # Create the directory if necessary
    if not os.path.exists(IMG_SAVE):
        os.makedirs(IMG_SAVE)

    if not os.path.exists(OUT_SAVE):
        os.makedirs(OUT_SAVE)

    # Truncate output.txt once at the very start of the run so each fresh
    # run starts clean; ScrapeText() then appends to it once per page.
    open(OUT_SAVE+"output.txt", 'wb').close()

    page = requests.get(url)       # retrieve a page from your favorite website
    soup = BeautifulSoup(page.text, 'html.parser')  # convert the page into soup

    #Calling Functions

    print('---------------------------------------------')
    ScrapeUrls(soup)
    print('\n')
    print('---------------------------------------------')
    for eachUrl in scrapedUrls:
        scrapedPage = requests.get(eachUrl)
        scrapedSoup = BeautifulSoup(scrapedPage.text, 'html.parser')
        print('\n')
        print('\n')
        ScrapeTitle(scrapedSoup)
        print('---------------------------------------------')
        ScrapeImage(scrapedSoup)
        print('---------------------------------------------')
        print('\n')
        ScrapePhone(scrapedSoup.get_text())
        print('---------------------------------------------')
        print('\n')
        ScrapeZipCode(scrapedPage.text)

        ScrapeText(scrapedSoup)

    printCorpusInfo(OUT_SAVE)

    print('\n\nScript Complete')
