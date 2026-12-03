# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 23: Function: average of list
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def average(lst):
    return sum(lst) / len(lst)

print("Average =", average([10, 20, 30, 40]))
