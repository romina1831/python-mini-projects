from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton, QLabel
from PyQt5 import uic
import sys
import random


class UI(QMainWindow):

    def __init__(self):
        super(UI, self).__init__()

        # Load the UI file
        uic.loadUi("toe.ui", self)

        # -------------------------
        # Game variables
        # -------------------------

        # Keep track of turns
        self.counter = 0

        # Scores
        self.x_score = 0
        self.o_score = 0

        # -------------------------
        # Define widgets
        # -------------------------

        self.buttons = [
            self.findChild(QPushButton, f"pushButton_{i}")
            for i in range(1, 10)
        ]

        # Reset button
        self.button10 = self.findChild(
            QPushButton,
            "pushButton_10"
        )

        # Main game label
        self.label = self.findChild(
            QLabel,
            "label"
        )

        # Score labels
        self.x_score_label = self.findChild(
            QLabel,
            "label_x_score"
        )

        self.o_score_label = self.findChild(
            QLabel,
            "label_o_score"
        )

        # -------------------------
        # Connect buttons
        # -------------------------

        for button in self.buttons:
            button.clicked.connect(
                lambda checked, b=button: self.clicker(b)
            )

        # Reset current game
        self.button10.clicked.connect(self.reset)

        # Show initial scores
        self.update_score()

        # Initial message
        self.label.setText("Your Turn - X")

        # Show the app
        self.show()

    # =========================================================
    # SCORE SYSTEM
    # =========================================================

    def update_score(self):
        """
        Update the score labels.
        """

        self.x_score_label.setText(
            f"X: {self.x_score}"
        )

        self.o_score_label.setText(
            f"O: {self.o_score}"
        )

    # =========================================================
    # CHECK WIN
    # =========================================================

    def checkWin(self):

        # All possible winning combinations
        winning_combinations = [

            # Rows
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),

            # Columns
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),

            # Diagonals
            (0, 4, 8),
            (2, 4, 6)
        ]

        # Check all combinations
        for a, b, c in winning_combinations:

            text = self.buttons[a].text()

            if (
                text != ""
                and text == self.buttons[b].text()
                and text == self.buttons[c].text()
            ):

                self.win(
                    self.buttons[a],
                    self.buttons[b],
                    self.buttons[c]
                )

                return True

        # Check for draw
        if all(
            button.text() != ""
            for button in self.buttons
        ):

            self.label.setText("Draw!")

            self.disable()

            return True

        return False

    # =========================================================
    # WIN
    # =========================================================

    def win(self, a, b, c):

        # Highlight winning buttons
        a.setStyleSheet(
            "QPushButton {color: red;}"
        )

        b.setStyleSheet(
            "QPushButton {color: red;}"
        )

        c.setStyleSheet(
            "QPushButton {color: red;}"
        )

        # Get winner
        winner = a.text()

        # Show winner and increase score
        if winner == "X":

            self.label.setText("You Win!")

            self.x_score += 1

        elif winner == "O":

            self.label.setText("Computer Wins!")

            self.o_score += 1

        # Update scores
        self.update_score()

        # Disable board
        self.disable()

    # =========================================================
    # DISABLE BOARD
    # =========================================================

    def disable(self):

        for button in self.buttons:
            button.setEnabled(False)

    # =========================================================
    # PLAYER CLICK
    # =========================================================

    def clicker(self, button):

        # Don't allow clicking an occupied button
        if button.text() != "":
            return

        # Player always plays X
        button.setText("X")
        button.setEnabled(False)

        # Increase turn counter
        self.counter += 1

        # Check if player won
        game_finished = self.checkWin()

        if game_finished:
            return

        # Computer's turn
        self.label.setText("Computer's Turn...")

        self.computer_move()

    # =========================================================
    # FIND WINNING MOVE
    # =========================================================

    def find_winning_move(self, mark):

        for button in self.buttons:

            if button.text() == "":

                # Temporarily put the mark
                button.setText(mark)

                # Check if this move wins
                if self.has_won():

                    # Remove temporary mark
                    button.setText("")

                    return button

                # Remove temporary mark
                button.setText("")

        return None

    # =========================================================
    # CHECK WIN WITHOUT CHANGING SCORE
    # =========================================================

    def has_won(self):

        winning_combinations = [

            # Rows
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),

            # Columns
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),

            # Diagonals
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in winning_combinations:

            text = self.buttons[a].text()

            if (
                text != ""
                and text == self.buttons[b].text()
                and text == self.buttons[c].text()
            ):

                return True

        return False

    # =========================================================
    # COMPUTER MOVE
    # =========================================================

    def computer_move(self):

        # ---------------------------------
        # 1. Can computer win?
        # ---------------------------------

        winning_button = self.find_winning_move("O")

        if winning_button:

            computer_button = winning_button

        else:

            # ---------------------------------
            # 2. Can player win?
            # Block the player
            # ---------------------------------

            blocking_button = self.find_winning_move("X")

            if blocking_button:

                computer_button = blocking_button

            else:

                # ---------------------------------
                # 3. Otherwise choose randomly
                # ---------------------------------

                empty_buttons = [
                    button
                    for button in self.buttons
                    if button.text() == ""
                ]

                if not empty_buttons:
                    return

                computer_button = random.choice(
                    empty_buttons
                )

        # ---------------------------------
        # Computer plays O
        # ---------------------------------

        computer_button.setText("O")
        computer_button.setEnabled(False)

        # Increase turn counter
        self.counter += 1

        # Check if computer won
        game_finished = self.checkWin()

        if game_finished:
            return

        # Player's turn
        self.label.setText("Your Turn - X")

    # =========================================================
    # RESET CURRENT GAME
    # =========================================================

    def reset(self):

        # Clear the board
        for button in self.buttons:

            button.setText("")

            button.setEnabled(True)

            button.setStyleSheet(
                "QPushButton {color: #797979;}"
            )

        # Reset turn counter
        self.counter = 0

        # Start with player's turn
        self.label.setText("Your Turn - X")


# =============================================================
# START APPLICATION
# =============================================================

app = QApplication(sys.argv)

UIWindow = UI()

app.exec_()
