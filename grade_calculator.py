print("📘 SIMPLE GRADE CALCULATOR\n")

name = input("Enter student name: ")

scores = []

for i in range(1, 4):
    score = float(input(f"Enter score {i}: "))
    scores.append(score)

average = sum(scores) / len(scores)

if average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 45:
    grade = "D"
else:
    grade = "F"

student_result = {
    "Name": name,
    "Scores": scores,
    "Average": average,
    "Grade": grade
}

print("\n--- STUDENT RESULT ---")
for key, value in student_result.items():
    print(f"{key}: {value}")

print("\nData type of student_result:", type(student_result))
