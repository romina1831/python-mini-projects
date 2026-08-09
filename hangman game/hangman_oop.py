from hangmanList import word_list
import random

STAGES=['''
    +---+
    |   |
    O   |
    /|\  |
    / \  |
        |
    =========
    ''', '''
    +---+
    |   |
    O   |
    /|\  |
    /    |
        |
    =========
    ''', '''
    +---+
    |   |
    O   |
    /|\  |
        |
        |
    =========
    ''', '''
    +---+
    |   |
    O   |
    /|   |
        |
        |
    =========''', '''
    +---+
    |   |
    O   |
    |   |
        |
        |
    =========
    ''', '''
    +---+
    |   |
    O   |
        |
        |
        |
    =========
    ''', '''
    +---+
    |   |
        |
        |
        |
        |
    =========
    ''']


class Hangman:
    
    def __init__(self):
        self.selected_word = random.choice(word_list)
        self.chances = 6
        self.word_display = ["_"] * len(self.selected_word)
        self.guessed_letters = []
        


    def start(self):
        print(f"Word: {' '.join(self.word_display)}")
        print("And here is the hang: ")
        print(STAGES[6])
        print("________________________________________________________")

        
    
    def get_guess(self):
        guess=input("Please enter your guess letter: ").lower().strip()
        return guess


    def check_guess(self,guess):
        
        if len(guess)!=1:
            print("Please enter just one letter.")
            return False
        if not guess.isalpha():
            print("Please enter a valid letter.")
            return False
        print("________________________________________________________")
            
                
        if guess in self.guessed_letters:
            print("You have already guessed this letter.")
            print("________________________________________________________")
            return False
        
        self.guessed_letters.append(guess)
        return True

     

    def update_display(self,guess):
            """Reveal every occurrence of the guessed letter."""
            i=0
            for ch in self.selected_word:
                if guess==ch:
                    self.word_display[i]=ch
                i+=1
            


    def show_result(self,guess):
            if guess in self.selected_word:
                print(f"Your guess is right, continue to win {' '.join(self.word_display)}")
                print("________________________________________________________")

            else:    
                self.chances-=1
                print(f"Oopsi, your guess is wrong. Be carefull you have {self.chances} left.")
                print (STAGES[self.chances])
                print("________________________________________________________")




    def check_win(self):
            if "_" not in self.word_display:
                print("Congratulations! You won the game")
                return True

            if self.chances==0:
                print(f"You lost, the correct answer was {self.selected_word}.")
                return True
            
            return False
    

    def play(self):

        while(self.chances>0):

            guess=self.get_guess()
            guess_status =self.check_guess(guess)
            if guess_status== False: continue
            self.update_display(guess)
            self.show_result(guess)
            check_win_status = self.check_win ()
            if check_win_status==True: break

