"""
Level 1 - Task 3: Word Counter
---------------------------------
Reads a text file provided by the user and counts the
total number of words in it. Also shows the top 10 most
frequent words as a bonus.
"""

import os
from collections import Counter  # Used for counting word frequencies


def count_words(filepath):
    """
    Read the file at 'filepath' and return:
      - total word count (int)
      - a Counter with per-word frequencies
    Raises FileNotFoundError if the file does not exist.
    """

    # Check that the file actually exists before trying to open it
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: '{filepath}'")

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # split() with no arguments splits on any whitespace and
    # handles multiple spaces / newlines automatically
    words = content.split()

    # Convert all words to lowercase and strip punctuation
    # so that "Hello," and "hello" are counted as the same word
    cleaned_words = [
        word.strip(".,!?;:\"'()-[]{}").lower()
        for word in words
        if word.strip(".,!?;:\"'()-[]{}").isalpha()  # keep only alphabetic tokens
    ]

    total = len(cleaned_words)
    frequency = Counter(cleaned_words)

    return total, frequency


def main():
    print("===== Word Counter =====")

    filepath = input("Enter the path to the text file: ").strip()

    try:
        total, frequency = count_words(filepath)

        print(f"\nTotal words: {total}")

        # Show the top 10 most common words
        print("\nTop 10 most frequent words:")
        for rank, (word, count) in enumerate(frequency.most_common(10), start=1):
            print(f"  {rank:>2}. '{word}' — {count} time(s)")

    except FileNotFoundError as e:
        # Friendly error message when the file path is wrong
        print(f"\nError: {e}")
    except Exception as e:
        # Catch any other unexpected errors
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()
