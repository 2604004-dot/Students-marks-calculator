# Student Marks Calculator

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "Fail"

print("=== Student Marks Calculator ===")
name = input("Enter student name: ")
roll = input("Enter roll number: ")

marks = []
for i in range(1, 6):
    m = float(input(f"Enter marks for Subject {i} (out of 100): "))
    marks.append(m)

total = sum(marks)
average = total / len(marks)
grade = calculate_grade(average)

print("\n--- Result ---")
print(f"Name: {name}")
print(f"Roll No: {roll}")
print(f"Marks: {marks}")
print(f"Total: {total} / 500")
print(f"Average: {average:.2f}")
print(f"Grade: {grade}")
