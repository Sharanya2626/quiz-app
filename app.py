print("Welcome to Quiz Game!\n")
questions = {
    "What is the capital of India? ": "delhi",
    "Which language is used for DevOps scripting? ": "python",
    "What is 2 + 2? ": "4",
    "Which company made Windows? ": "microsoft"
}
score = 0
for question, answer in questions.items():
    user_answer = input(question).lower()
    if user_answer == answer:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong!\n")
print("Your final score is:", score, "/", len(questions))