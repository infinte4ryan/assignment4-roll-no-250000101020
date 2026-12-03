# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 34: Count uppercase and lowercase
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def count_case(s):
    up = sum(1 for c in s if c.isupper())
    low = sum(1 for c in s if c.islower())
    return up, low

up, low = count_case("Hello World From Python")
print("Uppercase =", up, "| Lowercase =", low)
