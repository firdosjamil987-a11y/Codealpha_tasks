import random

# Step 1: Create a list of words
words = ["python", "apple", "tiger", "chair", "robot"]

# Step 2: Randomly select a word
secret_word = random.choice(words)

# Step 3: Create a list to display guessed letters
guessed_letters = []
for letter in secret_word:
    guessed_letters.append("_")

# Step 4: Set number of allowed wrong guesses
wrong_guesses = 0
max_wrong = 6

print("🎮 Welcome to Hangman Game!")

# Step 5: Game loop
while wrong_guesses < max_wrong and "_" in guessed_letters:

    print("\nWord:", " ".join(guessed_letters))
    guess = input("Enter a letter: ").lower()

    # If letter already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")

    # If guess is correct
    elif guess in secret_word:
        print("Correct guess! \/")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_letters[i] = guess

    # If guess is wrong
    else:
        print("Wrong guess! X")
        wrong_guesses += 1
        print("Remaining attempts:", max_wrong - wrong_guesses)

# Final Result
if "_" not in guessed_letters:
    print("\n Congratulations! You won!")
    print("The word was:", secret_word)
else:
    print("\n Game Over!")
    print("The word was:", secret_word)