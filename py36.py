# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 36: Local variables
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def demo():
    x = 10  # local variable
    print("Inside function, x =", x)

demo()
try:
    print(x)
except NameError as e:
    print("Outside function ->", e)
