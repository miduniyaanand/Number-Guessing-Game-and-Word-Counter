
import random
import string
from collections import Counter


# Function 1: Number Guessing Game
def number_guessing_game():

    best_score = 0

    while True:

        secret_number = random.randint(1, 100)
        attempts = 5
        score = 100

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 5 attempts")

        while attempts > 0:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100")
                    continue

                attempts -= 1

                if guess == secret_number:
                    print("Congratulations! Correct guess!")
                    print("Your score:", score)

                    if score > best_score:
                        best_score = score

                    break

                elif guess > secret_number:
                    print("Too High!")

                else:
                    print("Too Low!")

                score -= 10

                print("Attempts remaining:", attempts)

            except ValueError:
                print("Invalid input! Enter a whole number.")

        else:
            print("\nGame Over!")
            print("The correct number was:", secret_number)
            print("Your score:", score)

        print("Best Score:", best_score)

        choice = input("\nPlay again? (yes/no): ").lower()

        if choice != "yes":
            break


# Function 2: Word Counter
def count_words():

    path = input("\nEnter text file name (sample.txt): ")

    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    counts = Counter(words)

    print("\n===== WORD COUNT RESULTS =====")

    print("Total words:", sum(counts.values()))
    print("Unique words:", len(counts))

    print("\nTop 10 Most Common Words")
    print("---------------------------")

    for word, number in counts.most_common(10):
        print(f"{word:<15}{number:>5}")


# Main Menu
while True:

    print("\n==============================")
    print("       PROJECT 02")
    print("==============================")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Quit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        count_words()

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
