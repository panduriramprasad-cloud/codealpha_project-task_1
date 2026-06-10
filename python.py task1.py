import random

def play_hangman():
    # Predefined list of 5 words
    words = ["python", "alpha", "intern", "script", "coding"]
    word_to_guess = random.choice(words)
    guessed_word = ["_"] * len(word_to_guess)
    
    incorrect_guesses_left = 6
    guessed_letters = []

    print("Welcome to Hangman!")
    
    while incorrect_guesses_left > 0 and "_" in guessed_word:
        print("\nWord: " + " ".join(guessed_word))
        print(f"Incorrect guesses remaining: {incorrect_guesses_left}")
        print("Guessed letters:", ", ".join(guessed_letters))
        
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
            
        guessed_letters.append(guess)

        if guess in word_to_guess:
            print(f"Good job! '{guess}' is in the word.")
            # Reveal the letter in the guessed_word list
            for i in range(len(word_to_guess)):
                if word_to_guess[i] == guess:
                    guessed_word[i] = guess
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses_left -= 1

    # End game conditions
    if "_" not in guessed_word:
        print(f"\nCongratulations! You guessed the word: {word_to_guess}")
    else:
        print(f"\nGame over! You ran out of guesses. The word was: {word_to_guess}")

if __name__ == "__main__":
    play_hangman()
