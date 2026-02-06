print("🧠 WELCOME TO THE PYTHON QUIZ\n")

score = 0

questions = [
    {
        "question": "What data type is used to store text?",
        "answer": "string"
    },
    {
        "question": "Which data type stores whole numbers?",
        "answer": "int"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "answer": "#"
    },
    {
        "question": "What data type stores multiple items in key-value pairs?",
        "answer": "dictionary"
    },
    {
        "question": "Which keyword is used to check conditions?",
        "answer": "if"
    }
]

for q in questions:
    print(q["question"])
    user_answer = input("Your answer: ").lower()

    if user_answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print("❌ Wrong!")
        print("Correct answer:", q["answer"], "\n")

print("🎯 QUIZ COMPLETED")
print(f"Your score: {score} / {len(questions)}")

if score == len(questions):
    print("🔥 Excellent! Perfect score.")
elif score >= 3:
    print("👍 Good job! Keep practicing.")
else:
    print("💪 Don’t worry, try again.")
