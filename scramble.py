"""
CAPP Camp Booster #3: Working Pairs and Handling Merge Conflicts

A simple program for quessing a word from a scrambled version of the word.

The idea for this game came from from an iD Tech blog post:
https://www.idtech.com/blog/easy-games-to-make-in-python.
"""

import random
import os
import sys

def scramble_word(word):
    """
    Scramble the letters in a word

    Args:
        word (str): the word to scramble

    Returns (str): the scrambled text
    """
    # random.sample creates a list of len(word) letters
    # by sampling without replacement from the word.
    # The join concatates the indivudal letters into a single word.
    return "".join(random.sample(word, len(word)))

def play_scramble(word):
    """
    Play a round of scramble

    Args:
        word (str): the scrambled word to guess
    """
    scrambled = scramble_the_word(word)
    print(f"Scrambled word: {scrambled}\n")

    attempts = 3
    while attempts > 0:
        guess = input("Guess the word: ").lower()
        if guess == word:
            print("Correct, good job!")
            break
        else:
              attempts -= 1
            print(f"Wrong! {attempts} attempts left.\n")

    if attempts = 0:
        print(f"Game over! The correct word was {word}.")

        
def read_word_file(filename):
    """
    Read the list of possible words from the specified file

    Args:
        filename (str): the name of the word file

    Returns (List(str)): the list of words to use
    """
    try:
        f = open(filename)
            
    except IOError:
        print(f"Cannot open: {filename}", file=sys.stderr)
        sys.exit(1)

    # read the words from the file and convert them
    # to all lower case.
    data = f.read().lower()
    words = data.split()

    # we are done with the file, close it.
    f.close()

    return words


if __name__ == "__main__":
    if len(sys.argv) == 1:
        filename = "test_words.txt"
    else:
        filename = sys.argv[1]

    words = read_word_file(filename)
    word = random.choice(words)
    play_scramble(word)
    

