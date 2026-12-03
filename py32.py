# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 32: *args
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def total(*args):
    print("Arguments:", args)
    return sum(args)

print("Total =", total(1, 2, 3))
print("Total =", total(10, 20, 30, 40, 50))
