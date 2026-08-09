# Tic-Tac-Toe 🎮

A simple Tic-Tac-Toe game built with **Python** and **PyQt5**.

The player plays as **X** against the computer, which plays as **O**. The computer can detect winning moves, block the player's winning moves, and otherwise choose a random available position.

## Features

*  Player vs Computer
*  Player plays as X
*  Computer plays as O
*  Computer can:

   * Make a winning move when possible
   * Block the player's winning move
   * Choose a random move otherwise
*  Detects winning combinations
*  Detects draws
*  Keeps track of X and O scores
*  Reset the current game
*  Highlights the winning combination

## Technologies

* Python
* PyQt5
* Qt Designer

## Project Structure

```text
tic-tac-toe game/
│
├── toe.py
├── toe.ui
├── assets/
│   └── screenshot.png
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/tic-tac-toe game.git
cd tic-tac-toe
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run

Start the game with:

```bash
python toe.py
```

## How to Play

* You play as **X**.
* Click an empty square to make your move.
* The computer automatically makes its move as **O**.
* The first player to get three marks in a row, column, or diagonal wins.
* Use the **Reset** button to start a new round.

## Screenshot

<p align="center">
  <img src="assets/screenshot.png" alt="Tic-Tac-Toe Screenshot" width="250">
</p>

## Future Improvements

Possible improvements include:

* Add difficulty levels
* Implement a stronger AI using the Minimax algorithm
* Add sound effects
* Add player name customization
* Add a game history
* Improve animations and visual effects

## Author

Created as a Python practice project.