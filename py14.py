# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 14: Function: square and cube
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def square_cube(n):
    return n ** 2, n ** 3

sq, cu = square_cube(4)
print("Square =", sq, "| Cube =", cu)
