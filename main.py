import random
import string

WORDLIST_FILENAME = "words.txt"

# -----------------------------------
# Helper code (Provided in assignment)
# -----------------------------------

def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    """
    print("Loading word list from file...")
    with open(WORDLIST_FILENAME, 'r') as inFile:
        line = inFile.readline()
        wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist


def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)
    Returns a word from wordlist at random
    """
    return random.choice(wordlist)


wordlist = load_words()

# -----------------------------------
# Problem 2 – Helper Functions
# -----------------------------------

def is_word_guessed(secret_word, letters_guessed):
    """
    Returns True if all letters of secret_word are in letters_guessed
    """
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True


def get_guessed_word(secret_word, letters_guessed):
    """
    Returns string with guessed letters and _ for unguessed letters
    """
    result = ""
    for letter in secret_word:
        if letter in letters_guessed:
            result += letter
        else:
            result += "_ "
    return result


def get_available_letters(letters_guessed):
    """
    Returns string of letters not yet guessed
    """
    available = ""
    for letter in string.ascii_lowercase:
        if letter not in letters_guessed:
            available += letter
    return available


# -----------------------------------
# Problem 3 – Hangman Game
# -----------------------------------

def hangman(secret_word):
    print("Welcome to the game Hangman!")
    print("I am thinking of a word that is", len(secret_word), "letters long.")
    print("You have 3 warnings left.")
    print("-------------")

    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []

    while guesses_remaining > 0 and not is_word_guessed(secret_word, letters_guessed):

        print("You have", guesses_remaining, "guesses left.")
        print("Available letters:", get_available_letters(letters_guessed))
        guess = input("Please guess a letter: ").lower()

        # Invalid input
        if not guess.isalpha() or len(guess) != 1:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print("Oops! That is not a valid letter. You have",
                      warnings_remaining, "warnings left:",
                      get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print("Oops! That is not a valid letter. You have no warnings left so you lose one guess:",
                      get_guessed_word(secret_word, letters_guessed))
            print("-------------")
            continue

        # Already guessed
        if guess in letters_guessed:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print("Oops! You've already guessed that letter. You have",
                      warnings_remaining, "warnings left:",
                      get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print("Oops! You've already guessed that letter. You have no warnings left so you lose one guess:",
                      get_guessed_word(secret_word, letters_guessed))
            print("-------------")
            continue

        letters_guessed.append(guess)

        # Correct guess
        if guess in secret_word:
            print("Good guess:", get_guessed_word(secret_word, letters_guessed))

        # Incorrect guess
        else:
            print("Oops! That letter is not in my word:",
                  get_guessed_word(secret_word, letters_guessed))

            if guess in "aeiou":
                guesses_remaining -= 2
            else:
                guesses_remaining -= 1

        print("-------------")

    # Game Over
    if is_word_guessed(secret_word, letters_guessed):
        score = guesses_remaining * len(set(secret_word))
        print("Congratulations, you won!")
        print("Your total score for this game is:", score)
    else:
        print("Sorry, you ran out of guesses. The word was", secret_word)


# -----------------------------------
# Problem 4 – Hints
# -----------------------------------

def match_with_gaps(my_word, other_word):
    """
    Returns True if other_word matches my_word pattern
    """
    my_word_clean = my_word.replace(" ", "")

    if len(my_word_clean) != len(other_word):
        return False

    for i in range(len(my_word_clean)):
        if my_word_clean[i] == "_":
            if other_word[i] in my_word_clean:
                return False
        elif my_word_clean[i] != other_word[i]:
            return False

    return True


def show_possible_matches(my_word):
    matches = []
    for word in wordlist:
        if match_with_gaps(my_word, word):
            matches.append(word)

    if len(matches) == 0:
        print("No matches found")
    else:
        print("Possible word matches are:")
        for word in matches:
            print(word, end=" ")
        print()


def hangman_with_hints(secret_word):
    print("Welcome to the game Hangman!")
    print("I am thinking of a word that is", len(secret_word), "letters long.")
    print("You have 3 warnings left.")
    print("-------------")

    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []

    while guesses_remaining > 0 and not is_word_guessed(secret_word, letters_guessed):

        print("You have", guesses_remaining, "guesses left.")
        print("Available letters:", get_available_letters(letters_guessed))
        guess = input("Please guess a letter: ").lower()

        # HINT FEATURE
        if guess == "*":
            show_possible_matches(get_guessed_word(secret_word, letters_guessed))
            print("-------------")
            continue

        # Invalid input
        if not guess.isalpha() or len(guess) != 1:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print("Oops! That is not a valid letter. You have",
                      warnings_remaining, "warnings left:",
                      get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print("Oops! That is not a valid letter. You have no warnings left so you lose one guess:",
                      get_guessed_word(secret_word, letters_guessed))
            print("-------------")
            continue

        # Already guessed
        if guess in letters_guessed:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print("Oops! You've already guessed that letter. You have",
                      warnings_remaining, "warnings left:",
                      get_guessed_word(secret_word, letters_guessed))
            else:
                guesses_remaining -= 1
                print("Oops! You've already guessed that letter. You have no warnings left so you lose one guess:",
                      get_guessed_word(secret_word, letters_guessed))
            print("-------------")
            continue

        letters_guessed.append(guess)

        if guess in secret_word:
            print("Good guess:", get_guessed_word(secret_word, letters_guessed))
        else:
            print("Oops! That letter is not in my word:",
                  get_guessed_word(secret_word, letters_guessed))
            if guess in "aeiou":
                guesses_remaining -= 2
            else:
                guesses_remaining -= 1

        print("-------------")

    if is_word_guessed(secret_word, letters_guessed):
        score = guesses_remaining * len(set(secret_word))
        print("Congratulations, you won!")
        print("Your total score for this game is:", score)
    else:
        print("Sorry, you ran out of guesses. The word was", secret_word)


# -----------------------------------
# Run Game
# -----------------------------------

if __name__ == "__main__":
    secret_word = choose_word(wordlist)
    hangman_with_hints(secret_word)