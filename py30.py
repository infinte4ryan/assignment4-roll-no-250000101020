# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 30: Keyword arguments
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def student(name, roll, marks):
    print(f"Name: {name}, Roll: {roll}, Marks: {marks}")

student(marks=90, name=NAME, roll=ROLL_NO)
