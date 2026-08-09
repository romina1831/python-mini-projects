# Hangman Game 🎮

A simple **Hangman game** built with Python using **Object-Oriented Programming (OOP)** concepts.

The player has to guess the hidden word one letter at a time. The game provides a limited number of attempts, and the hangman drawing is updated after each incorrect guess.

##  Features

*  Random word selection
*  Letter-by-letter guessing
*  Limited number of attempts
*  Prevents repeated guesses
*  Input validation
*  Win and lose detection
*  Hangman drawing updates after incorrect guesses
*  Object-Oriented design using a `Hangman` class

##  Project Structure

```text
hangman game/
│
├── main.py
├── hangman_oop.py
└── hangmanList.py
```

### `main.py`

The entry point of the application. It creates a `Hangman` object and starts the game.

### `hangman_oop.py`

Contains the main `Hangman` class and the game logic, including:

* Selecting a random word
* Getting user guesses
* Validating guesses
* Updating the displayed word
* Managing remaining attempts
* Checking win/loss conditions

### `hangmanList.py`

Contains the list of words used by the game.

##  How to Play

1. Run `main.py`.
2. The game randomly selects a word.
3. The hidden word is displayed using `_`.
4. Enter one letter at a time.
5. If the letter is correct, its position(s) will be revealed.
6. If the letter is incorrect, you lose one attempt.
7. Guess the complete word before all attempts are used to win.

## ▶ How to Run

Make sure Python is installed on your system.

Clone the repository and navigate to the Hangman folder:

```bash
cd hangman game
```

Run the game:

```bash
python main.py
```

No external libraries are required. The project uses Python's built-in `random` module.

##  Concepts Practiced

This project was created to practice several Python programming concepts:

* Classes and Objects
* `__init__` constructor
* Instance attributes
* Methods
* Lists
* Loops
* Conditional statements
* Functions
* Input validation
* Random selection
* Game loops
* Basic Object-Oriented Programming

##  Future Improvements

Possible improvements for future versions:

* Add difficulty levels
* Add categories for words
* Add a graphical interface using PyQt5
* Add a score system
* Add multiple rounds

##  Author

Created as a Python practice project.
