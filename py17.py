# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 17: Function: factorial
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print("5! =", factorial(5))
print("0! =", factorial(0))
