# Web Scraper + NLTK Analyzer (Capstone)

## Description

A capstone tool combining web scraping and natural language processing. It crawls a target site
starting from a given URL, follows same-site relative links (`href="/..."`) one level deep, and
for each page found extracts:

- **Page Title**: the HTML `<title>` tag
- **Images**: downloads all images on the page to a local `IMAGES/` directory
- **Phone Numbers**: regex-based extraction of possible phone numbers from the page text
- **Zip Codes**: regex-based extraction of possible 5-digit zip codes from the page text
- **Full Page Text**: all visible text nodes (script/style/meta/etc. excluded), appended to
  `OUTPUT/output.txt`

Once every page has been crawled, the accumulated text in `OUTPUT/output.txt` (covering *every*
page scraped in the run, not just the last one) is loaded as an NLTK corpus and analyzed for:

- **Vocabulary**: sorted list of unique words across the whole site
- **Nouns**: words tagged `NN` (singular noun) by NLTK's POS tagger
- **Verbs**: words tagged `VB` (base-form verb) by NLTK's POS tagger

Uses `requests` for HTTP requests, `BeautifulSoup` for HTML parsing, and `nltk` for the
vocabulary/noun/verb analysis.

## Usage

### With command-line argument:
```bash
python web_scraper_nlp.py https://example.com
```

### With interactive prompt:
```bash
python web_scraper_nlp.py
Enter the target URL: https://example.com
```

### Prerequisites (one-time NLTK setup)

Before first use, download the required NLTK data:

```python
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
```

These downloads are one-time only and are cached locally. After the initial download, the NLTK
portion of the tool works completely offline (the scraping portion still needs live network
access to reach the target site).

## Dependencies

Install required packages:
```bash
pip install requests beautifulsoup4 nltk
```

## Important Notes

- **Live HTTP Requests**: This tool makes live HTTP requests to whatever URL you provide, plus
  requests to every same-site relative link it discovers one level deep, plus a request per image
  found on each of those pages. Ensure you have permission to scrape the target website, and
  expect it to generate meaningfully more traffic than the plain `web-scraper` tool.
- **Output Accumulation**: `OUTPUT/output.txt` is truncated once at the start of each run, then
  each crawled page's text is *appended* to it — so after a full run it contains the concatenated
  text of every page scraped, not just the last one.
- **Runtime Directories**: `IMAGES/` and `OUTPUT/` are created automatically in the current
  working directory if they don't already exist; neither is committed with pre-populated content.

## Example Output

```
Script: WebScraper
Version 1.0
Author: Raven Sims

---------------------------------------------
[+]Urls/Links from website:  https://example.com
https://example.com/about


---------------------------------------------


[+]Finding title of webpage:  https://example.com/about
About - Example
---------------------------------------------
[+]Extracting Images from:  https://example.com/about
[+]Please Wait
Processing Image: /images/team.png
  >> Saved Image: ./IMAGES/team.png
---------------------------------------------

Possible Phone Numbers: []
---------------------------------------------

Possible zipcodes found: []

Processing Files :
['output.txt']
Please wait ...

Vocabulary listing: [...]

Nouns from Website [...]

Verbs from Website [...]


Script Complete
```
