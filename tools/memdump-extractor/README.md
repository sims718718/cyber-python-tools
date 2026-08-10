# memdump-extractor

Tools for extracting and analyzing data from binary memory dumps.

## What it does

This package contains two complementary scripts for forensic analysis of binary memory dumps:

### email_url_extractor.py

Extracts email addresses and URLs from a binary memory dump using regex patterns. The script:
- Searches for email patterns matching standard email format
- Searches for URLs matching common protocols (http, https, ftp, etc.)
- Counts occurrences of each email and URL
- Displays results in sorted PrettyTable format

### string_extractor.py

Extracts printable ASCII strings from a binary memory dump. The script:
- Searches for sequences of 5-12 alphabetic characters
- Counts occurrences of each string
- Displays results in a sorted PrettyTable format

## Usage

### email_url_extractor.py

Run with default bundled sample:
```bash
python email_url_extractor.py
```

Run with a specific binary file:
```bash
python email_url_extractor.py /path/to/memdump.bin
```

### string_extractor.py

Run the script and enter the filename when prompted:
```bash
python string_extractor.py
```

When prompted, enter the filename (e.g., `memdump.bin`).

## Sample Data

A sample memory dump file (`memdump.bin`, 174,308 bytes) is included for testing.

## Requirements

- Python 3.6+
- `prettytable` package

Install dependencies:
```bash
pip install prettytable
```

## Author

Raven Sims
