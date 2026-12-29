# Word Report

A beginner-friendly Python program that reads a UTF-8 text file, counts its lines and cleaned words, and displays the five most common words.

## Files
- `word_report.py` — the Python program
- `notes.txt` — sample fictional input file
- `output_notes.txt` — sample successful run
- `output_missing.txt` — sample missing-file run

## Requirements
Python 3.8 or later. No third-party packages are required.

## Run the program
Open a terminal in this folder and run:

```bash
python word_report.py notes.txt
```

To test missing-file handling:

```bash
python word_report.py missing.txt
```

The program opens files with `with open(..., encoding="utf-8")`, normalizes words to lowercase, strips punctuation from both ends, and uses `collections.Counter` to find the five most common words.
