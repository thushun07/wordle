import random
from colorama import Fore, Back, Style, init
init(autoreset=True) #Ends color formatting after each print statement
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)

try:
    from WordleAI import WordleAI as WordleAI
except ModuleNotFoundError:
    print("WordleAI.py is not found.")

from wordle_secret_words import get_secret_words
from valid_wordle_guesses import get_valid_wordle_guesses

class Wordle:

    def __init__(self):

        self.secret_word = self.generate_secret_word()
        self.valid_guesses = set(get_valid_wordle_guesses())
        self.secret_words = set(get_secret_words())
        self.all_prev_guess = []
        self.ai = WordleAI(get_secret_words, get_valid_wordle_guesses)

    def generate_secret_word(self) -> str:
        """Choose a random secret word from the official word list"""

        return random.choice(list(get_secret_words()))


    def previous_guesses(self, word) -> set: #list of strings
        """Keeps track of previous guesses"""
        #Keep track of when game ends to clear list
        if word not in self.all_prev_guess:
            self.all_prev_guess.append(word)

    def is_valid_word(self, word) -> bool:
        """Returns a boolean if guess is found in valid_wordle_guesses"""
        #everytime we want to print out a word, we want to call this method

        if word.upper() in self.valid_guesses and word.upper() not in self.all_prev_guess: #checks if already guessed
            self.previous_guesses(word)
            return True

        return False

    def game_finished(self, word) -> bool:
        """Determines if game was finished"""

        if word == self.secret_word: #if word is the same
            return True
        elif len(self.all_prev_guess) >= 6: #if we go over six guesses or are on our sixth guess
            return True
        return False

    def print_board(self):
        """prints the board after each input"""

        wordle_string = ""
        fat_board = ""

        #use user input () and get_feedback() in order to print out colors according to uppercase, lowercase, and "-"
        for guess in self.all_prev_guess:

            board_string = ""
            wordle_string = self.ai.get_feedback(guess, self.secret_word)

            for i in range(len(wordle_string)):
                if wordle_string[i].isupper(): #if correct, green
                    board_string += Back.GREEN+Style.BRIGHT+guess[i]+Style.RESET_ALL
                elif wordle_string[i].islower(): #if right letter, yellow
                    board_string += Back.YELLOW+Style.BRIGHT+guess[i]+Style.RESET_ALL
                else:
                    board_string += Back.BLACK+Style.BRIGHT+guess[i]+Style.RESET_ALL

            fat_board += board_string + "\n"

        return fat_board

    def play(self):

        secret_word = self.generate_secret_word()

        while True:
            guess = input("Enter a word: ").upper() #asks user input

            if guess == "H":
                print("Here is your hint: " + self.ai.guess(self.all_prev_guess, self.ai.feedback_string))
                continue

            if not self.is_valid_word(guess): #if not valid

                print("Invalid guess or already guessed!")
                continue

            self.previous_guesses(guess)
            #append to previous guesses so that it iterates through prev guess before printing board
            print(self.print_board())

            if self.game_finished(guess):
                print(f"Game Finished! The word was {self.secret_word}")
                break


if __name__ == "__main__":

    game = Wordle()
    game.play()
