# NLTK Transcript Analyzer Tool

## Description

A menu-driven Natural Language Toolkit (NLTK) exploration tool for analyzing text corpora. This tool provides comprehensive statistics and analysis features for a collection of transcript documents:

- **Corpus Length**: Total character count in the corpus
- **Token Count**: Number of tokens (words/punctuation) found
- **Vocabulary Size**: Count of unique words in the corpus
- **Word Search**: Find and count occurrences of specific words
- **Concordance**: Display context around word occurrences
- **Similarities**: Find words similar to a seed word
- **Word Index**: Locate the first occurrence of a word
- **Vocabulary Frequency Table**: Display all unique words sorted with their occurrence counts

The tool uses `nltk` for natural language processing and `prettytable` for formatted output display.

## Usage

### Prerequisites (One-time setup)

Before first use, download the required NLTK data:

```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
```

These downloads are one-time only and are cached locally. After the initial download, the tool works completely offline.

### Running the tool

```bash
python transcript_analyzer.py
```

When prompted, enter the path to the corpus directory (e.g., `corpus` or `./corpus`), then use the numbered menu to explore the corpus:

```
Path: corpus

==========NLTK Query Options =========
[1]    Print Length of Corpus
[2]    Print Number of Token Found
[3]    Print Vocabulary Size
[4]    Search for Word Occurrence
[5]    Generate Concordance
[6]    Generate Similarities
[7]    Print Word Index
[8]    Print Vocabulary
[0]    Exit NLTK Experimentation
```

Select an option by entering the corresponding number (0-8).

## Dependencies

Install required packages:
```bash
pip install nltk prettytable
```

## Corpus Format

The tool expects a directory containing `.txt` files. The included `corpus/` directory contains four trial transcript files from the O.J. Simpson case (Trial-January-11.txt through Trial-January-26.txt, totaling approximately 732 KB).

To use with a different corpus, provide the path to any directory containing `.txt` files.

## Important Notes

- **NLTK Data Prerequisite**: The tool requires internet access on first use to download NLTK data (punkt tokenizer, stopwords, and POS tagger). This data is cached and reused, so subsequent runs work offline.
- **Corpus Loading**: Larger corpora may take a few moments to process on startup (tokenization and analysis initialization).
- **Interactive Menus**: Each menu option waits 3 seconds before returning to the menu, allowing time to read output.

## Example Session

```
Welcome to the NLTK Query Experimentation
Please wait loading NLTK ...

Input full path name where intended corpus file or files are stored
Format for Windows e.g. ./corpus

Path: corpus

Processing Files :
['Trial-January-11.txt', 'Trial-January-13.txt', 'Trial-January-24.txt', 'Trial-January-26.txt']
Please wait ...

==========NLTK Query Options =========
[1]    Print Length of Corpus
...

Enter Selection (0-8) >> 3

Calculating Vocabulary Size...
45320

Press Enter to continue...
```
