# Web Scraper Tool

## Description

A Python web scraper tool that extracts and downloads content from a target webpage:
- **Page Title**: Extracts and displays the HTML `<title>` tag
- **URLs/Links**: Finds and lists all hyperlinks (`<a>` tags) on the page
- **Images**: Downloads all images found on the page to a local `IMAGES/` directory

Uses `requests` for HTTP requests and `BeautifulSoup` for HTML parsing.

## Usage

### With command-line argument:
```bash
python web_scraper.py https://example.com
```

### With interactive prompt:
```bash
python web_scraper.py
Enter the target URL: https://example.com
```

## Dependencies

Install required packages:
```bash
pip install requests beautifulsoup4
```

## Important Notes

- **Live HTTP Requests**: This tool makes live HTTP requests to whatever URL you provide. Ensure you have permission to scrape the target website.
- **Image Storage**: Downloaded images are saved to `./IMAGES/` in the current working directory. The directory is created automatically if it doesn't exist.
- **Performance**: Downloading large numbers of images may take time depending on network speed and image sizes.

## Example Output

```
Script: WebScraper
Version 1.0
Author: Raven Sims

---------------------------------------------
[+]Extracting Images from:  https://example.com
[+]Please Wait
Processing Image: /images/logo.png
  >> Saved Image: ./IMAGES/logo.png

---------------------------------------------
[+]Finding title of website:  https://example.com
Example Domain

---------------------------------------------
[+]Urls/Links from website:  https://example.com
https://www.iana.org/domains/example

Script Complete
```
