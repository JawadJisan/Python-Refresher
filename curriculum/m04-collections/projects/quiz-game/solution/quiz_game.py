"""Quiz game: reference solution."""

QUESTIONS = [
    {
        "q": "Which keyword defines a function?",
        "options": ["func", "def", "function", "lambda"],
        "answer": "B",
    },
    {
        "q": "What does len([1, 2, 3]) return?",
        "options": ["2", "3", "4", "an error"],
        "answer": "B",
    },
    {
        "q": "Which of these is immutable?",
        "options": ["list", "dict", "set", "tuple"],
        "answer": "D",
    },
    {
        "q": "What is an empty dict?",
        "options": ["{}", "set()", "[]", "dict[]"],
        "answer": "A",
    },
]


def format_question(number, question):
    lines = [f"{number}. {question['q']}"]
    for letter, option in zip("ABCD", question["options"]):
        lines.append(f"{letter}. {option}")
    return "\n".join(lines)


def check_answer(question, guess):
    return guess.strip().upper() == question["answer"].upper()


def ask_letter():
    while True:
        guess = input("Your answer: ").strip().upper()
        if guess in ("A", "B", "C", "D"):
            return guess
        print("Please answer A, B, C or D.")


def run_quiz(questions):
    score = 0
    for number, question in enumerate(questions, start=1):
        print(format_question(number, question))
        if check_answer(question, ask_letter()):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The answer was {question['answer']}.")
    return score


def score_report(score, total):
    if total == 0:
        return "No questions."
    return f"You scored {score}/{total} ({round(score / total * 100)}%)"


def main():
    score = run_quiz(QUESTIONS)
    print(score_report(score, len(QUESTIONS)))


if __name__ == "__main__":
    main()
