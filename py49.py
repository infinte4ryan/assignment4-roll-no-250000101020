# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 49: Student marks module
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

import student_marks as sm
marks = [78, 85, 90, 67, 88]
print("Student:", NAME, "| Roll:", ROLL_NO)
print("Total      =", sm.total(marks))
print("Percentage =", sm.percentage(marks))
print("Grade      =", sm.grade(sm.percentage(marks)))
