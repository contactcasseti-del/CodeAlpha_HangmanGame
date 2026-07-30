# =============================================================================
# Project:    Hangman Game
# Internship: CodeAlpha Python Internship
# Author:     Aashu Raj
# Description: A beginner-friendly text-based Hangman game that runs in the
#              terminal. The player guesses letters to reveal a hidden word
#              within 6 attempts.
# =============================================================================

import random  # Built-in module to randomly select a word


# ---------------------------------------------------------------------------
# Predefined word list — exactly 5 words as required
# ---------------------------------------------------------------------------
WORD_LIST = ["python", "computer", "football", "programming", "developer"]

# Maximum number of wrong guesses allowed
MAX_ATTEMPTS = 6

# ASCII art stages of the hangman (index 0 = no mistakes, 6 = fully hanged)
HANGMAN_STAGES = [
    # Stage 0 — no wrong guesses yet
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",
    # Stage 1 — head
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",
    # Stage 2 — head + body
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",
    # Stage 3 — head + body + left arm
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    # Stage 4 — head + body + both arms
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========""",
    # Stage 5 — head + body + both arms + left leg
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========""",
    # Stage 6 — fully hanged (game over)
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========""",
]


def choose_word():
    """
    Randomly selects and returns one word from the predefined WORD_LIST.
    Uses Python's random.choice() to make the selection unpredictable.
    """
    return random.choice(WORD_LIST)


def display_word(secret_word, guessed_letters):
    """
    Builds and returns the current state of the word as a string.

    For each letter in the secret word:
      - If it has been guessed, show the letter.
      - Otherwise, show an underscore '_'.

    Parameters:
        secret_word     (str) : The word the player needs to guess.
        guessed_letters (set) : Letters the player has already guessed.

    Returns:
        str: Word display with spaces (e.g., "p y _ h _ n").
    """
    # Join letters with spaces for readability
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )


def get_guess(guessed_letters):
    """
    Prompts the player to enter a single letter and validates the input.

    Handles all invalid input cases:
      - Empty input
      - More than one character
      - Non-alphabetic characters (numbers, symbols)
      - Letters already guessed

    Parameters:
        guessed_letters (set): Set of letters already guessed by the player.

    Returns:
        str: A valid, single, lowercase, unguessed alphabetic character.
    """
    while True:
        # Prompt user and strip surrounding whitespace
        guess = input("\nEnter a letter: ").strip().lower()

        if len(guess) == 0:
            # Player pressed Enter without typing anything
            print("  [!] Input cannot be empty. Please enter a letter.")

        elif len(guess) > 1:
            # Player typed more than one character
            print("  [!] Please enter only ONE letter at a time.")

        elif not guess.isalpha():
            # Player entered a digit or special character
            print("  [!] Invalid input! Only alphabetic letters are allowed.")

        elif guess in guessed_letters:
            # Player tried a letter they already guessed
            print(f"  [!] You already guessed '{guess}'. Try a different letter.")

        else:
            # All validations passed — return the clean guess
            return guess


def play_game():
    """
    Runs one full round of the Hangman game.

    Flow:
      1. Choose a random secret word.
      2. Loop until the player wins or runs out of attempts.
      3. Display the hangman stage, current word, guesses, and attempts.
      4. Accept and validate a letter guess.
      5. Update game state based on whether the guess was correct.
      6. Announce the result at the end.
    """
    # --- Setup ---
    secret_word = choose_word()          # Randomly chosen hidden word
    guessed_letters = set()              # Tracks all letters guessed so far
    wrong_guesses = 0                    # Counter for incorrect guesses

    print("\n" + "=" * 50)
    print("         Welcome to HANGMAN!")
    print("=" * 50)
    print(f"  The word has {len(secret_word)} letters. Good luck!\n")

    # --- Main game loop ---
    while wrong_guesses < MAX_ATTEMPTS:

        # Show current hangman drawing
        print(HANGMAN_STAGES[wrong_guesses])

        # Show the word with guessed letters revealed
        current_display = display_word(secret_word, guessed_letters)
        print(f"\n  Word: {current_display}")

        # Show letters guessed so far (sorted for readability)
        if guessed_letters:
            print(f"  Guessed: {', '.join(sorted(guessed_letters))}")
        else:
            print("  Guessed: None")

        # Show remaining attempts
        remaining = MAX_ATTEMPTS - wrong_guesses
        print(f"  Attempts remaining: {remaining}")
        print("-" * 50)

        # Check if the player has already won (all letters revealed)
        if "_" not in current_display:
            print("\n  CONGRATULATIONS! You guessed the word!")
            print(f"  The word was: '{secret_word}'")
            print("=" * 50)
            return  # Exit the game loop — player won

        # Get a valid guess from the player
        guess = get_guess(guessed_letters)

        # Record the guess
        guessed_letters.add(guess)

        if guess in secret_word:
            # Correct guess — letter is in the word
            print(f"\n  Nice! '{guess}' is in the word!")
        else:
            # Incorrect guess — increment the wrong guess counter
            wrong_guesses += 1
            print(f"\n  Oops! '{guess}' is NOT in the word.")

    # --- Player ran out of attempts ---
    print(HANGMAN_STAGES[MAX_ATTEMPTS])       # Show the final (hanged) stage
    print("\n  GAME OVER! You've been hanged!")
    print("  Better luck next time!")
    print(f"  The correct word was: '{secret_word}'")
    print("=" * 50)


def play_again():
    """
    Asks the player if they want to start a new game.

    Keeps prompting until a valid 'y' or 'n' answer is received.

    Returns:
        bool: True if the player wants to play again, False otherwise.
    """
    while True:
        choice = input("\nDo you want to play again? (y/n): ").strip().lower()

        if choice == "y":
            return True   # Player wants another round
        elif choice == "n":
            return False  # Player is done
        else:
            print("  [!] Please enter 'y' for yes or 'n' for no.")


# ---------------------------------------------------------------------------
# Entry point — only runs when the script is executed directly
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("\n  Welcome to the CodeAlpha Python Internship — Hangman Game!")
    print("  Guess the hidden word one letter at a time. You have 6 tries.\n")

    # Keep playing as long as the player says yes
    while True:
        play_game()          # Run one full game round

        if not play_again():  # Ask if they want another round
            print("\n  Thanks for playing! Goodbye!\n")
            break            # Exit the outer loop
