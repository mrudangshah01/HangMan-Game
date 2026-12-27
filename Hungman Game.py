import random

word_list = ["apple", "banana", "grapes"]
lives = 6
chosen_word = random.choice(word_list)

display = ["_"] * len(chosen_word)
game_over = False

while not game_over:
    print(" ".join(display))
    guessed_letter = input("Enter your guessed letter: ").lower()

    if guessed_letter in chosen_word:
        for position, letter in enumerate(chosen_word):
            if letter == guessed_letter:
                display[position] = guessed_letter
    else:
        lives -= 1
        print(f"Wrong guess! You have {lives} lives left.")

    if "_" not in display:
        print(" ".join(display))
        print("You Win!")
        game_over = True
    elif lives == 0:
        print(f"You Lose! The word was {chosen_word}.")
        game_over = True

