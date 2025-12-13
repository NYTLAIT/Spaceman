import random

def stringafy_a_list(list):
    string = ''
    for char in list:
        string += char
    return string

def load_word(file):
    '''
    A function that reads a text file of words and randomly selects one to use as the secret word
        from the list.

    Returns: 
           string: The secret word to be used in the spaceman guessing game
    '''
    f = open(file, 'r')
    words_list = f.readlines()
    f.close()
    
    words_list = words_list[0].split(' ') #comment this line out if you use a words.txt file with each word on a new line
    secret_word = random.choice(words_list)
    return secret_word

def is_word_guessed(secret_word, letters_guessed):
    '''
    A function that checks if all the letters of the secret word have been guessed.

    Args:
        secret_word (string): the random word the user is trying to guess.
        letters_guessed (list of strings): list of letters that have been guessed so far.

    Returns: 
        bool: True only if all the letters of secret_word are in letters_guessed, False otherwise
    '''
    # TODO: Loop through the letters in the secret_word and check if a letter is not in lettersGuessed
    for char in secret_word:
        if char not in letters_guessed:
            return False
    return True


def get_guessed_word(secret_word, letters_guessed):
    '''
    A function that is used to get a string showing the letters guessed so far in the secret word and underscores for letters that have not been guessed yet.

    Args: 
        secret_word (string): the random word the user is trying to guess.
        letters_guessed (list of strings): list of letters that have been guessed so far.

    Returns: 
        string: letters and underscores.  For letters in the word that the user has guessed correctly, the string should contain the letter at the correct position.  For letters in the word that the user has not yet guessed, shown an _ (underscore) instead.
    '''

    #TODO: Loop through the letters in secret word and build a string that shows the letters that have been guessed correctly so far that are saved in letters_guessed and underscores for the letters that have not been guessed yet
    guessing = ''
    for char in secret_word:
        if char in letters_guessed:
            guessing += char
        else:
            guessing += '_'
    return guessing


def is_guess_in_word(guess, secret_word):
    '''
    A function to check if the guessed letter is in the secret word

    Args:
        guess (string): The letter the player guessed this round
        secret_word (string): The secret word

    Returns:
        bool: True if the guess is in the secret_word, False otherwise

    '''
    #TODO: check if the letter guess is in the secret word
    return guess in secret_word # in returns bool expression, no need to do if, its an operator I think


def spaceman(secret_word):
    '''
    A function that controls the game of spaceman. Will start spaceman in the command line.

    Args:
      secret_word (string): the secret word to guess.

    '''

    # Which they wanna do

    theme = input('Which theme would you like to play?\nChristmas | Spongebob | Halloween')
    while theme != 'Christmas' or theme != 'Spongebob' or theme != 'Halloween':
        theme = input('Please choose an available option!')
    if theme == 'Christmas':
        return 'Christmas.txt'

    #TODO: show the player information about the game according to the project spec
    print("Guess the word or Spaceman dies! Spaceman has 7 lives!")
    letters_guessed = []
    lives = 7

    while True: 

        #TODO: Ask the player to guess one letter per round and check that it is only one letter
        guess = input("Guess a letter: ")
        while len(guess) != 1 or not guess.isalpha() or guess in letters_guessed or not guess: #.isalpha() means is a letter
            if len(guess) != 1 or not guess.isalpha() or not guess:
                guess = input('Please enter 1 letter: ')
            elif guess in letters_guessed:
                guess = input('Already picked! Try another letter: ')

        #TODO: Check if the guessed letter is in the secret or not and give the player feedback
        if is_guess_in_word(guess, secret_word):
            print(f"\nWe savin' him! We savin' him!\n")
        else:
            lives -= 1
            print(f'\nWomp Womp!\nYou now have {lives} lives.\n')
        
        #TODO: show the guessed word so far
        letters_guessed.append(guess)
        guessing = get_guessed_word(secret_word, letters_guessed)
        print(f'Current status: {guessing}')
        letters_guessed_string = stringafy_a_list(letters_guessed)
        print(f'Letters guessed: {letters_guessed_string}')
        
        #TODO: check if the game has been won or lost
        if lives == 0:
            print('\nSpaceman died! You have lost!')
            print(f'The word was: {secret_word}')
            return
        elif is_word_guessed(secret_word, letters_guessed):
            print('\nGood work soldier! You have saved Spaceman!')
            return

#These function calls that will start the game
secret_word = load_word()
spaceman(secret_word)

# Repl no work if indented ex. must start on line 75 and call spaceman function instead of just doing 89 to 91
# return exits out the function, dont return spaceman() unless won or lost