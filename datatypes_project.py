print("WELCOME TO DATA TYPE EXPLORER\n")

name = input("Enter your name: ")

try:
    age = int(input("Enter your age: "))
    cgpa = float(input("Enter your CGPA: "))
except ValueError:
    print("❌ Please enter numbers only for age and CGPA")
    exit()

is_student = True
courses = ["Maths", "Physics", "Computer Science"]
birth_details = (2002, "Ghana")
skills = {"Python", "Trading", "Design", "Python"}

student_profile = {
    "name": name,
    "age": age,
    "cgpa": cgpa,
    "courses": courses,
    "skills": skills
}

print("\n--- STUDENT PROFILE ---")
for key, value in student_profile.items():
    print(key, ":", value)

print("\n--- DATA TYPES CHECK ---")
print(type(student_profile))
