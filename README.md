# Hangman Game 🎮

> **CodeAlpha Python Internship Project**
> A beginner-friendly, text-based Hangman game built entirely with Python's standard library.

---

## Project Overview

This project is a classic **Hangman** word-guessing game that runs completely in your terminal. A secret word is randomly selected from a predefined list, and the player attempts to uncover it by guessing one letter at a time. The player has a maximum of **6 incorrect guesses** before the game ends. After each game, the player can choose to play again or exit.

---

## Features

- 🎲 **Random word selection** from a curated list of 5 words
- 🎨 **ASCII art hangman** that evolves with each wrong guess (7 stages)
- 🔒 **Comprehensive input validation** covering:
  - Empty input
  - More than one character
  - Numbers and symbols
  - Duplicate guesses
- 📊 **Live game status** after every guess:
  - Current word state (revealed + hidden letters)
  - List of all letters guessed so far
  - Number of remaining attempts
- 🏆 **Win / Lose detection** with clear result messages
- 🔁 **Play-again prompt** to start a new game without restarting the script
- 🧩 **Modular design** with well-named, single-responsibility functions
- 📝 **Beginner-friendly comments** explaining every key step

---

## Technologies Used

| Technology | Version | Purpose |
|------------|---------|---------|
| Python     | 3.10+   | Core language |
| `random`   | Built-in | Random word selection |

> ✅ **No external libraries or pip installs required.**

---

## How to Run

### Prerequisites
- Python 3.10 or higher installed on your machine.
- Verify your version with:
  ```bash
  python --version
  ```

### Steps

1. **Clone or download** this repository to your local machine.

2. **Navigate** to the project folder:
   ```bash
   cd Hangman-Game
   ```

3. **Run** the game:
   ```bash
   python hangman.py
   ```

4. Follow the on-screen prompts to play!

---

## Folder Structure

```
Hangman-Game/
│── hangman.py      # Main game script — all game logic lives here
│── README.md       # Project documentation (this file)
```

---

## Sample Gameplay

```
  Welcome to the CodeAlpha Python Internship — Hangman Game!
  Guess the hidden word one letter at a time. You have 6 tries.

==================================================
         Welcome to HANGMAN!
==================================================
  The word has 6 letters. Good luck!


       -----
       |   |
           |
           |
           |
           |
    =========

  Word: _ _ _ _ _ _
  Guessed: None
  Attempts remaining: 6
--------------------------------------------------

Enter a letter: p

  Nice! 'p' is in the word!

  Word: p _ _ _ _ _
  Guessed: p
  Attempts remaining: 6
--------------------------------------------------

Enter a letter: z

  Oops! 'z' is NOT in the word.

  Word: p _ _ _ _ _
  Guessed: p, z
  Attempts remaining: 5
--------------------------------------------------

Enter a letter: y

  Nice! 'y' is in the word!

  ...

  CONGRATULATIONS! You guessed the word!
  The word was: 'python'
==================================================

Do you want to play again? (y/n): n

  Thanks for playing! Goodbye!
```

---

## Learning Outcomes

By studying and building this project, beginners will learn:

| Concept | Where It's Applied |
|---|---|
| **Functions** | `choose_word()`, `display_word()`, `get_guess()`, `play_game()`, `play_again()` |
| **Random module** | `random.choice()` to select a word |
| **Sets** | Tracking guessed letters with O(1) lookup |
| **String methods** | `.strip()`, `.lower()`, `.isalpha()`, `.join()` |
| **While loops** | Main game loop and input validation loop |
| **Conditional logic** | `if / elif / else` for game state decisions |
| **F-strings** | Displaying dynamic game info cleanly |
| **List comprehension** | Building the word display in `display_word()` |
| **PEP-8 formatting** | Naming, spacing, docstrings, and comments |
| **Modular design** | Separating concerns into focused functions |
| **`__name__ == "__main__"`** | Correct Python entry-point pattern |

---

## Author

**Aashu Raj**
CodeAlpha Python Internship

---

## License

This project is intended for educational purposes as part of the **CodeAlpha Python Internship**. Feel free to fork, modify, and learn from it.
