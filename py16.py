# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 16: Function: greatest of three
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c

print("Greatest =", greatest(12, 45, 30))
