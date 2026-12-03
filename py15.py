# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 15: Function: even or odd
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

print(7, "is", even_odd(7))
print(10, "is", even_odd(10))
