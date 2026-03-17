score = 0

questions = [
    {"question": "What is the capital of India? ", "answer": "delhi"},
    {"question": "Which language is used for DevOps scripting? ", "answer": "python"},
    {"question": "What is 2 + 2? ", "answer": "4"},
    {"question": "Which company made Windows? ", "answer": "microsoft"}
]

print("Welcome to Quiz Application!\n")

for q in questions:
    user_answer = input(q["question"]).lower()

    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! Correct answer is {q['answer']}\n")

print(f"Final Score: {score}/{len(questions)}")