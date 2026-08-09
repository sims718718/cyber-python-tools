# hash-firewall-log-parser

Two small, independent command-line utilities: a firewall log keyword scanner and a
recursive directory file hasher.

## What it does

### firewall_log_parser.py

Scans the bundled `redhat.txt` firewall/system log line by line, splits each line into
fields, and collects every unique field containing the substring "worm" (case-insensitive).
Prints the set of unique worm-related entries found in the log.

### file_hasher.py

Recursively walks a target directory (via `os.walk`) and computes the MD5 hash of every
file it finds, reading each file in 8 KB chunks so large files don't need to be loaded into
memory all at once. Prints a mapping of each file's full path to its MD5 hash.

## Usage

```bash
python firewall_log_parser.py
```

Reads the `redhat.txt` file bundled in this directory — no arguments needed.

```bash
python file_hasher.py [directory]
```

Hashes every file under `directory` (recursively). If no directory is given, it defaults
to the current working directory (`.`).

## Requirements

No external dependencies. Uses only the Python standard library (`os`, `sys`, `hashlib`).

## Author

Raven Sims
