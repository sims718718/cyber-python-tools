"""
VirusTotal file reputation scanner (in-class exercise version).
Recursively walks a directory, computes the MD5 hash of every file found, and
looks up each hash's reputation via the VirusTotal Public API.
See vt_client.py for the assignment submission version of this same tool.
Author: Raven Sims
"""

import json
import hashlib
import os

from virus_total_apis import PublicApi as VirusTotalPublicApi

# API key is never hardcoded — read it from the environment.
API_KEY = os.environ.get("VT_API_KEY")
if not API_KEY:
    raise SystemExit(
        "Error: set the VT_API_KEY environment variable with your VirusTotal API key."
    )


def hash_file(filename):
    """Returns the MD5 hash of the file passed into it."""

    # make a hash object
    h = hashlib.md5()

    # open file for reading in binary mode
    with open(filename, 'rb') as file:

        # loop till the end of the file, reading 8192 bytes at a time
        while True:
            chunk = file.read(8192)
            if not chunk:
                break
            h.update(chunk)

    # return the hex representation of digest
    return h.hexdigest()


def main():
    directory = input("Enter a directory: ")
    if not os.path.isdir(directory):
        print("Invalid Directory....please try again")
        return

    for root, dirs, files in os.walk(directory):

        # Walk the path from top to bottom.
        # For each file obtain the filename
        for fileName in files:
            path = os.path.join(root, fileName)
            fullPath = os.path.abspath(path)

            # Hashing the file with our hashing function
            sample_md5 = hash_file(fullPath)

            vt = VirusTotalPublicApi(API_KEY)

            response = vt.get_file_report(sample_md5)
            print(fileName, "Virustotal Results\n")
            print(json.dumps(response, sort_keys=False, indent=4))


if __name__ == "__main__":
    main()
