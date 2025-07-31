import sys
import os
from valid_wordle_guesses import get_valid_wordle_guesses
import copy
import random

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)

from wordle_secret_words import get_secret_words
from valid_wordle_guesses import get_valid_wordle_guesses

class WordleAI:
    def __init__(self, all_valid_words: list[str], valid_wordle_answers: list[str]):
        self.valid_guesses = all_valid_words
        self.possible_answers = valid_wordle_answers
        # Add additional data attributes as needed
        self.feedback_string = []

    def get_feedback(self, guess: str, secret_word: str) -> str:
        '''Generates a feedback string based on comparing a 5-letter guess with the secret word.
            The feedback string uses the following schema:
                - Correct letter, correct spot: uppercase letter ('A'-'Z')
                - Correct letter, wrong spot: lowercase letter ('a'-'z')
                - Letter not in the word: '-'

            Args:
                guess (str): The guessed word
                secret_word (str): The secret word

            Returns:
                str: Feedback string, based on comparing guess with the secret word

            Examples
            >>> AI = WordleAI(get_valid_wordle_guesses(), get_secret_words())
            >>> AI.get_feedback("lever", "EATEN") == "-e-E-"
            True
            >>> AI.get_feedback("LEVER", "LOWER") == "L--ER"
            True
            >>> AI.get_feedback("MOMMY", "MADAM") == "M-m--"
            True
            >>> AI.get_feedback("ARGUE", "MOTTO") == "-----"
            True
        '''
        guess = guess.upper() #changing it to uppercase
        guess = list(guess) #chaning to list so easier to iterate
        secret_word = list(secret_word) #secret word also list so easy to iterate
        answer = ["-", "-", "-", "-", "-"] #our answer is a list that's a series of hyphens initially

        for i in range(len(guess)): #iterating through the length of our guess
            if guess[i] == secret_word[i]:
                answer[i] = guess[i]
                secret_word[i] = "-" #to show that we used it

        for i in range(5):
            if answer[i] == "-":  # only check letters not already matched
                if guess[i] in secret_word:
                    answer[i] = guess[i].lower()
                    # remove the matched letter so it's not reused
                    secret_word[secret_word.index(guess[i])] = "-"

        answer = "".join(answer)

        self.feedback_string.append(answer)

        return answer

    def guess(self, guesses: list[str], feedback: list[str]) -> str:
        '''Analyzes feedback from previous guesses/feedback (if any) to make a new guess

        Args:
            guesses (list): A list of string guesses, which could be empty
            feedback (list): A list of feedback strings, which could be empty

        Returns:
            str: a valid guess that is exactly 5 uppercase letters
        '''
        #feedback is the list of previous guesses, suggests a new word
            #tries to minimize the amount of letters that haven't been used so isn't in any of the previous words
            #not a word that have been used too

        potential_word_list = copy.deepcopy(list(get_secret_words()))
        bad_Letters = []

        if len(guesses) == 0: #if there are no previous guesses, return a basic starter word
            return "SLATE" #most optimal according to natalia and eben

        for i in range(len(feedback)): #iterate through feedback list
            for j in range(len(feedback[i])): #iterate through individual characters in ur feedback string
                char = feedback[i][j]
                if char == "-": #if letter not used
                    #check if guesses[i] exists and has length > j
                    if i < len(guesses) and j < len(guesses[i]):
                        bad_Letters.append(guesses[i][j]) #access the letter from original word and append to bad letters list

        filtered_list = []

        for i in range(len(potential_word_list)):
            potential_word = potential_word_list[i] #iter through potential word list

            skip = False

            # Skip if already guessed
            for j in range(len(guesses)):
                if potential_word == guesses[j]:
                    skip = True
                    break
            if skip:
                continue

            # Skip if contains any letters already used and not valid
            for letter in range(len(potential_word)):
                if potential_word[letter] in bad_Letters:
                    skip = True
                    break
            if skip:
                continue

            for i in range(len(feedback)):
                fb = feedback[i] #feedback string
                guess_word = guesses[i] #corresponding guess
                for j in range(len(fb)): #loops through the characters in the feedback string
                    char = fb[j] #initializes char var
                    if char.isupper() and potential_word[j] != char: # If feedback shows a green letter, potential word has same pos let
                        skip = True
                        break
                if skip:
                    break
            if skip:
                continue

            # Skip if yellow letter is in the same position
            for m in range(len(feedback)):
                for n in range(len(feedback[m])):
                    char = feedback[m][n] #init char
                    if char.islower() and potential_word[n] == char.upper(): #if the char is misplaced and is in the same place in pot guess, skip
                        skip = True
                        break
                if skip:
                    break

            if not skip:
                filtered_list.append(potential_word)

        if len(filtered_list) == 0: #if the filtered list is somehow??? empty, return slate
            return "SLATE"

        return random.choice(filtered_list)

if __name__ == "__main__":
    AI = WordleAI(get_valid_wordle_guesses(), get_secret_words())
    print(AI.get_feedback("MOMMY", "MADAM")) #"L--ER"
    guesses = ["CRANE", "CATER"]
    feedback = ["cra-e", "cater"]
    print(AI.guess(guesses, feedback)) #REACT
