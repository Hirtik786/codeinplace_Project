"""
Hangman Game
A simple final project using core programming concepts:
loops, functions, lists, strings, and conditionals.
"""

import random

WORDS = [
    "python", "computer", "keyboard", "function", "variable",
    "loop", "string", "stanford", "program", "developer"
]

MAX_GUESSES = 6

HANGMAN_PICS = [
    """
       ------
       |    |
       |
       |
       |
       |
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    """
]


def choose_word():
    """Randomly select a word from the WORDS list."""
    return random.choice(WORDS)


def get_display_word(word, guessed_letters):
    """Return the word with unguessed letters hidden as underscores."""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def is_word_guessed(word, guessed_letters):
    """Check if every letter in the word has been guessed."""
    for letter in word:
        if letter not in guessed_letters:
            return False
    return True


def play_hangman():
    word = choose_word()
    guessed_letters = []
    wrong_guesses = 0

    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters. You have {MAX_GUESSES} wrong guesses allowed.\n")

    while wrong_guesses < MAX_GUESSES:
        print(HANGMAN_PICS[wrong_guesses])
        print("Word: " + get_display_word(word, guessed_letters))
        print(f"Wrong guesses remaining: {MAX_GUESSES - wrong_guesses}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'none'}")

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try a different one.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.\n")
            if is_word_guessed(word, guessed_letters):
                print(HANGMAN_PICS[wrong_guesses])
                print(f"Congratulations! You guessed the word: {word.upper()}")
                return
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    print(HANGMAN_PICS[MAX_GUESSES])
    print(f"Game over! You ran out of guesses. The word was: {word.upper()}")


def main():
    play_again = "yes"
    while play_again.lower() in ["yes", "y"]:
        play_hangman()
        play_again = input("\nPlay again? (yes/no): ").strip()
        print()
    print("Thanks for playing Hangman!")


if __name__ == "__main__":
    main()
