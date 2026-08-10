# file-processor

Walks a directory and extracts file metadata.

## What it does

The `file_processor.py` tool processes files in a specified directory and displays detailed metadata for each file, including:

- File path
- File size (in bytes)
- File creation time
- File modification time
- File owner UID
- Hexadecimal representation of the file header (first 20 bytes)

Uses the `FileProcessor` class to encapsulate file metadata extraction and header processing.

## How to run

```bash
python file_processor.py
```

When prompted, enter the path to the directory containing files to process. For example:

```
Enter the path to the file you want to process: sample_files
```

The script will then process each file in that directory and print its metadata.

## Dependencies

- Python standard library only (no external packages required)
  - `os`
  - `time`
  - `binascii`

## Sample output

```
Processing File(s) ...

-----------------------------------------------
FileName:                sample_files\hjgavsdf.txt
File Size:           28 Bytes
File Created Time:   Sun Aug  9 17:58:04 2026
File Modified Time:  Sun Aug  9 17:58:04 2026
File owner UID:  0
File header in hex:  b'736f6d65206f7468657220737475666620666f72'
-----------------------------------------------
FileName:                sample_files\tets.txt
File Size:           26 Bytes
File Created Time:   Sun Aug  9 17:58:06 2026
File Modified Time:  Sun Aug  9 17:58:06 2026
File owner UID:  0
File header in hex:  b'7468697320697320736f6d7468696e6720692063'


Script End
```

(Timestamps, path separators, and owner UID above reflect an actual run on
Windows; exact values will vary by platform and by when you run it.)
