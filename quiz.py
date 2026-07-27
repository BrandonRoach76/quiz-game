import random
import sys

# Windows consoles often default to cp1252, which can't encode emoji.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ANSI color codes for a colorful terminal output
class Color:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    END = "\033[0m"

QUESTIONS = [
    {
        "question": "What does 'PEP 8' refer to in Python?",
        "options": ["A style guide", "A package manager", "A testing framework", "A version of Python"],
        "answer": "A style guide",
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "function", "lambda"],
        "answer": "def",
    },
    {
        "question": "What data type is returned by the 'range()' function?",
        "options": ["list", "tuple", "range object", "generator"],
        "answer": "range object",
    },
    {
        "question": "Which of these is a mutable data type?",
        "options": ["tuple", "str", "list", "int"],
        "answer": "list",
    },
    {
        "question": "What does the '__init__' method do in a class?",
        "options": ["Deletes an object", "Initializes a new object", "Imports a module", "Iterates over a list"],
        "answer": "Initializes a new object",
    },
    {
        "question": "Which symbol is used for exponentiation in Python?",
        "options": ["^", "**", "//", "%%"],
        "answer": "**",
    },
    {
        "question": "What is the output of 'bool(0)' in Python?",
        "options": ["True", "False", "0", "Error"],
        "answer": "False",
    },
    {
        "question": "Which module is commonly used for working with regular expressions?",
        "options": ["regex", "re", "pyregex", "restring"],
        "answer": "re",
    },
    {
        "question": "What does 'list comprehension' provide a concise way to do?",
        "options": ["Delete lists", "Create lists", "Sort dictionaries", "Read files"],
        "answer": "Create lists",
    },
    {
        "question": "Which built-in function returns the number of items in an object?",
        "options": ["count()", "size()", "len()", "length()"],
        "answer": "len()",
    },
]


def print_header():
    print(f"{Color.HEADER}{Color.BOLD}")
    print("=" * 50)
    print("   🐍 PYTHON TRIVIA QUIZ 🎉")
    print("=" * 50)
    print(f"{Color.END}")


def ask_question(index, q):
    print(f"\n{Color.CYAN}{Color.BOLD}❓ Question {index}: {q['question']}{Color.END}")
    options = q["options"][:]
    random.shuffle(options)
    for i, opt in enumerate(options, start=1):
        print(f"  {Color.BLUE}{i}. {opt}{Color.END}")

    while True:
        choice = input(f"{Color.YELLOW}👉 Your answer (1-{len(options)}): {Color.END}").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print(f"{Color.RED}⚠️  Please enter a number between 1 and {len(options)}.{Color.END}")


def run_quiz():
    print_header()
    score = 0
    questions = QUESTIONS[:]
    random.shuffle(questions)

    for i, q in enumerate(questions, start=1):
        selected = ask_question(i, q)
        if selected == q["answer"]:
            print(f"{Color.GREEN}✅ Correct! Great job!{Color.END}")
            score += 1
        else:
            print(f"{Color.RED}❌ Wrong! The correct answer was: {q['answer']}{Color.END}")

    show_results(score, len(questions))


def show_results(score, total):
    print(f"\n{Color.HEADER}{Color.BOLD}")
    print("=" * 50)
    print("   🏁 QUIZ COMPLETE 🏁")
    print("=" * 50)
    print(f"{Color.END}")

    percentage = (score / total) * 100
    print(f"{Color.BOLD}📊 Score: {score}/{total} ({percentage:.0f}%){Color.END}\n")

    if percentage == 100:
        print(f"{Color.GREEN}🏆 Perfect score! You're a Python wizard! 🐍✨{Color.END}")
    elif percentage >= 80:
        print(f"{Color.GREEN}🌟 Excellent work! You really know your stuff! 🎉{Color.END}")
    elif percentage >= 50:
        print(f"{Color.YELLOW}👍 Not bad! Keep practicing and you'll master it. 💪{Color.END}")
    else:
        print(f"{Color.RED}📚 Keep studying — you'll get there! Practice makes perfect. 🚀{Color.END}")


if __name__ == "__main__":
    try:
        run_quiz()
    except KeyboardInterrupt:
        print(f"\n{Color.RED}👋 Quiz interrupted. Goodbye!{Color.END}")
