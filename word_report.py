import sys
from collections import Counter

PUNCTUATION = ".,!?;:()[]{}\"'“”‘’—-"

def make_word_report(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Sorry, the file '{filename}' was not found.")
        return
    except OSError as error:
        print(f"Sorry, the file could not be opened: {error}")
        return

    words = []
    for line in lines:
        for word in line.split():
            cleaned_word = word.lower().strip(PUNCTUATION)
            if cleaned_word:
                words.append(cleaned_word)

    print(f"File: {filename}")
    print(f"Line count: {len(lines)}")
    print(f"Word count: {len(words)}")
    print("Five most common words:")
    for word, count in Counter(words).most_common(5):
        print(f"{word}: {count}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python word_report.py <filename>")
    else:
        make_word_report(sys.argv[1])
