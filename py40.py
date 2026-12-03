# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 40: Same local name in two functions
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def first():
    value = 10
    print("first() value  =", value)

def second():
    value = 99
    print("second() value =", value)

first()
second()
print("Each function has its own separate local 'value'.")
