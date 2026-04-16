import random

# A basic set of flashcards: Polish word -> English translation
flashcards = {
    'dom': 'house',
    'kot': 'cat',
    'pies': 'dog',
    'jabłko': 'apple',
    'książka': 'book',
    'samochód': 'car',
    'szkoła': 'school',
    'pracować': 'to work',
    'pić': 'to drink',
    'jeść': 'to eat'
}

def quiz():
    words = list(flashcards.keys())
    random.shuffle(words)
    score = 0
    for word in words:
        user_answer = input(f"What is the English translation for '{word}'? ")
        correct_answer = flashcards[word]
        if user_answer.strip().lower() == correct_answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. The correct answer is '{correct_answer}'.")
        print()
    print(f'Your final score is {score} out of {len(words)}.')

if __name__ == '__main__':
    quiz()
