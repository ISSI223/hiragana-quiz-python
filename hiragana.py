import random

cards = {
    "あ": "a",
    "い": "i",
    "う": "u",
    "え": "e",
    "お": "o",
    "か": "ka",
    "き": "ki",
    "く": "ku",
    "け": "ke",
    "こ": "ko",
    "さ": "sa",
    "し": "shi",
    "す": "su",
    "せ": "se",
    "そ": "so"
}

score = 0
mistakes = []

quiz_letters = random.sample(list(cards.keys()), 15)
for i, letter in enumerate(quiz_letters):
    answer = input(f"Question {i + 1}/15 - What is {letter}? ").strip().lower()

    if answer == cards[letter]:
        print("Correct!/n")
        score += 1
    else:
        print(f"Wrong, it is {cards[letter]}/n")
        mistakes.append(letter)

print(f"Done! Your score: {score}/15")
if mistakes:
    print("Practice these again", mistakes)
else:
    print("Perfect score! No mistakes!")
input("\nPress Enter to exit...")
