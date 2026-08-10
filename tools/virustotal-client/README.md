# virustotal-client

Two small command-line scripts that recursively hash every file in a directory tree and
look up each hash's reputation via the VirusTotal Public API.

## What it does

Both `vt_example.py` and `vt_client.py` do the same thing (`vt_example.py` is the in-class
exercise version; `vt_client.py` is the assignment submission version — they're kept as two
files to mirror the original coursework, but their logic is identical):

1. Prompt for a directory path.
2. Walk that directory recursively (`os.walk`), and for every file found:
   - Compute its MD5 hash, reading the file in 8 KB chunks so large files don't need to be
     loaded into memory all at once.
   - Submit the hash to the [VirusTotal Public API](https://developers.virustotal.com/reference/file-report)
     via the `virus_total_apis` client and print the JSON reputation report for that hash.

## How to run

```bash
python vt_example.py
```
or
```bash
python vt_client.py
```

You'll be prompted:

```
Enter a directory:
```

Enter a path to the directory you want scanned. Every file under it (recursively) will be
hashed and looked up.

## Requirements

- Python 3
- [`virustotal-api`](https://pypi.org/project/virustotal-api/) (imported as `virus_total_apis`
  — note the PyPI package name and the import name differ):

  ```bash
  pip install virustotal-api
  ```

### VT_API_KEY environment variable (required)

Both scripts require a VirusTotal API key, read from the `VT_API_KEY` environment variable.
**No API key is hardcoded anywhere in this tool** — the scripts check for the variable at
startup and exit immediately with a clear error message if it isn't set, rather than failing
partway through with an unrelated API error.

1. Get a free API key by creating an account at [virustotal.com](https://www.virustotal.com/)
   and visiting your profile's API key page.
2. Set the environment variable before running either script:

   ```bash
   # macOS/Linux
   export VT_API_KEY="your-api-key-here"

   # Windows (PowerShell)
   $env:VT_API_KEY = "your-api-key-here"
   ```

If `VT_API_KEY` is unset, both scripts exit with:

```
Error: set the VT_API_KEY environment variable with your VirusTotal API key.
```

**Security note:** the original coursework version of this script had a live-looking
VirusTotal API key hardcoded directly in the source file. That has been removed — this tool
intentionally never hardcodes a key, and reads it from the environment instead so it's never
committed to source control.

## Author

Raven Sims
