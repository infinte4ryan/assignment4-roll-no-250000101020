# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 38: Local vs global, same name
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

x = "global"

def func():
    x = "local"
    print("Inside function :", x)

func()
print("Outside function:", x)
