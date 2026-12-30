#!/usr/bin/env python3
"""Count words in a short sentence."""


def count_words(text):
    # split by spaces and count
    words = text.split()
    return len(words)


def main():
    # example message
    sentence = "Python is fun to learn"
    total = count_words(sentence)
    print("Sentence:", sentence)
    print("Word count:", total)
    # simple length check
    print("Characters:", len(sentence))


if __name__ == "__main__":
    main()
