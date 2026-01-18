import random, os
from colorama import Fore, Back, Style, init

# https://www.geeksforgeeks.org/python/clear-screen-python/
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

init(autoreset=True)    # Automatyczny reset kolorów po każdym princie
def getWordsFromFile(length):
    with open("slowa.txt", encoding="utf-8") as file:
        words = []
        for word in file.read().split():
            word = word.strip().upper()
            if len(word) == length:
                words.append(word)
        return words


def pickWord(words):
    return random.choice(words)

def checkUserInput(userInput):
    return len(userInput) == wordLength and userInput in words_set


# Settings
wordLength = 5
max_guesses = 6

words_list = getWordsFromFile(wordLength)
# https://www.w3schools.com/python/python_sets.asp
# umożliwia szybszą późniejszą weryfikację istnienia słów niż lista
words_set = set(words_list)
word = pickWord(words_list)

guesses = []


def guess():
    return input("\nGuess a word: ").strip().upper()

def displayAttempts(guesses):
    for guess in guesses:
        colored_letters = []
        # https://www.w3schools.com/python/ref_func_enumerate.asp
        # enumerate zwraca indeks i wartość np. [(0, 'lizak'), (1, 'kotek'), (2, 'burta')]
        for i, letter in enumerate(guess):
            if letter == word[i]:
                colored_letters.append(Back.GREEN + letter + Style.RESET_ALL)
            elif letter in word:
                colored_letters.append(Back.YELLOW + letter + Style.RESET_ALL)
            else:
                colored_letters.append(Back.LIGHTBLACK_EX + letter + Style.RESET_ALL)
        print(' '.join(colored_letters))

    for _ in range(max_guesses - len(guesses)):
        print(' '.join([Back.LIGHTBLACK_EX + "_" + Style.RESET_ALL for _ in range(wordLength)]))

error_msg = ""

while len(guesses) < max_guesses:
    clear_console()
    displayAttempts(guesses)

    if error_msg:
        print(error_msg)
        error_msg = ""

    g = guess()

    if not checkUserInput(g):
        error_msg = f"\n{Back.RED}Podano niepoprawne słowo. Musi mieć {wordLength} liter i istnieć w liście słów."
        continue
    else:
        guesses.append(g)

    if g == word:
        print("\n" + Back.GREEN + "   WYGRANA!   " + Style.RESET_ALL)
        print(f"Hasło: {word}")
        break

else:
    clear_console()
    displayAttempts(guesses)
    print("\n" + Back.RED + "  PRZEGRANA!  " + Style.RESET_ALL)
    print(f"Prawidłowe hasło to: {word} \n")