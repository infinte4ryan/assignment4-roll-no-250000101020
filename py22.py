# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 22: Function: largest element
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def largest(lst):
    big = lst[0]
    for x in lst:
        if x > big:
            big = x
    return big

print("Largest =", largest([12, 98, 34, 76]))
