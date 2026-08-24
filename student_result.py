# Student Result Analyzer
# Created by: Aditya Kumar Shukla

print("===== STUDENT RESULT ANALYZER =====")

name = input("Enter student name: ")

subjects = ["Python", "Data Science", "Computer Networks", "Java", "Mathematics"]
marks = []

for subject in subjects:
    mark = float(input(f"Enter marks in {subject}: "))
    marks.append(mark)

total = sum(marks)
percentage = total / len(subjects)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 40:
    grade = "E"
else:
    grade = "F"

print("\n===== RESULT =====")
print("Student Name:", name)
print("Total Marks:", total, "/", len(subjects) * 100)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)

if percentage >= 40:
    print("Result: PASS ✅")
else:
    print("Result: FAIL ❌")
