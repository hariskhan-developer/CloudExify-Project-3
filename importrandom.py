

 
QUESTIONS = [
    {
        "question": "What is the output of print(2 ** 3)?",
        "options": {"A": "6", "B": "8", "C": "9", "D": "23"},
        "answer": "B"
    },
    {
        "question": "Which keyword defines a function?",
        "options": {"A": "function", "B": "define", "C": "def", "D": "func"},
        "answer": "C"
    },
    {
        "question": "What data type is: x = [1, 2, 3]?",
        "options": {"A": "tuple", "B": "dict", "C": "string", "D": "list"},
        "answer": "D"
    },
    {
        "question": "How do you get user input?",
        "options": {"A": "get()", "B": "input()", "C": "read()", "D": "scan()"},
        "answer": "B"
    },
    {
        "question": "What does len([1, 2, 3, 4]) return?",
        "options": {"A": "3", "B": "5", "C": "4", "D": "0"},
        "answer": "C"
    },
    {
        "question": "Which loop runs while a condition is True?",
        "options": {"A": "for", "B": "while", "C": "if", "D": "do"},
        "answer": "B"
    },
    {
        "question": "How do you create a comment in Python?",
        "options": {"A": "//", "B": "/* */", "C": "#", "D": "--"},
        "answer": "C"
    },
    {
        "question": "What does print(type(3.14)) output?",
        "options": {"A": "int", "B": "float", "C": "str", "D": "num"},
        "answer": "B"
    },
    {
        "question": "How do you open a file for reading?",
        "options": {"A": "open('f','w')", "B": "open('f','a')", "C": "open('f','r')", "D": "open('f','x')"},
        "answer": "C"
    },
    {
        "question": "What is output of print('Hello'[0])?",
        "options": {"A": "Hello", "B": "H", "C": "e", "D": "o"},
        "answer": "B"
    },
    
    {
        "question": "Which operator is used for integer floor division?",
        "options": {"A": "/", "B": "//", "C": "%", "D": "**"},
        "answer": "B"
    },
    {
        "question": "How do you add an element to the end of a list?",
        "options": {"A": "add()", "B": "insert()", "C": "append()", "D": "extend()"},
        "answer": "C"
    },
    {
        "question": "What does range(3) generate?",
        "options": {"A": "1, 2, 3", "B": "0, 1, 2", "C": "0, 1, 2, 3", "D": "1, 2"},
        "answer": "B"
    },
    {
        "question": "Which data type stores Key-Value pairs?",
        "options": {"A": "List", "B": "Tuple", "C": "Set", "D": "Dictionary"},
        "answer": "D"
    },
    {
        "question": "What keyword is used for conditional execution in Python?",
        "options": {"A": "if", "B": "switch", "C": "when", "D": "try"},
        "answer": "A"
    }
]

 
def load_high_score():
    """Reads the high score from highscore.txt file."""
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_high_score(score):
    """Saves new high score if current score is higher."""
    current_high = load_high_score()
    if score > current_high:
        with open("highscore.txt", "w") as f:
            f.write(str(score))
        print(f"\n🎉 NEW HIGH SCORE: {score}!")
        return True
    return False

 
def ask_question(question_data, q_number, total):
    """Displays a question, validates user input, and checks the answer."""
    print(f"\nQuestion {q_number} of {total}")
    print("-" * 40)
    print(question_data["question"])
    print()

  
    for letter, option in question_data["options"].items():
        print(f"  {letter}) {option}")
    print()

    
    while True:
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            break
        print("❌ Invalid Input! Please enter A, B, C, or D only.")

    # Check Answer
    correct = question_data["answer"]
    if answer == correct:
        print("✅ CORRECT! Well done!")
        return True
    else:
        correct_text = question_data["options"][correct]
        print(f"❌ WRONG! Correct answer was {correct}) {correct_text}")
        return False

 
def get_grade(score, total):
    """Calculates grade and returns performance message."""
    percentage = (score / total) * 100
    if percentage >= 90:
        return "A", "Excellent! Outstanding performance!"
    elif percentage >= 80:
        return "B", "Great job! Very good performance!"
    elif percentage >= 70:
        return "C", "Good. You passed with decent marks."
    elif percentage >= 60:
        return "D", "You passed but need improvement."
    else:
        return "F", "You did not pass. Keep practicing!"

def show_results(score, total):
    """Prints the final summary box."""
    percentage = (score / total) * 100
    grade, message = get_grade(score, total)

    print("\n" + "=" * 40)
    print("         QUIZ COMPLETED!")
    print("=" * 40)
    print(f" Score      : {score} / {total}")
    print(f" Percentage : {percentage:.1f}%")
    print(f" Grade      : {grade}")
    print(f" Result     : {message}")
    print("=" * 40)

 
def play_quiz():
    """Runs a single round of 10 random questions."""
     
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    game_questions = questions[:10]

    score = 0
    total = len(game_questions)
    high_score = load_high_score()

    print("=" * 40)
    print("   CLOUDEXIFY PYTHON QUIZ GAME")
    print("=" * 40)
    print(f" Questions  : {total}")
    print(f" High Score : {high_score}")
    print(" Answer with A, B, C, or D")
    print("=" * 40)

    input("Press Enter to start...")

     
    for i, question in enumerate(game_questions, 1):
        if ask_question(question, i, total):
            score += 1

    
    show_results(score, total)
    save_high_score(score)

def main():
    """Main loop to handle Replay (Play Again)."""
    while True:
        play_quiz()
        print()
        again = input("Play again? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            print("Thanks for playing! Goodbye! 👋")
            break

if __name__ == "__main__":
    main()