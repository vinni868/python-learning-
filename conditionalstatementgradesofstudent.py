# Grades of a Student Conditional Statement
grade = float(input("Enter the student's grade: "))

if grade >= 90:
    print("The student has an A grade.")
elif grade >= 80 and grade < 90:
    print("The student has a B grade.")
elif grade >= 70 and grade < 80:
    print("The student has a C grade.")
else:
    print("The student has a D or F grade.")