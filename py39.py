# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 39: Modify global with global keyword
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

counter = 0

def increment():
    global counter
    counter += 1

for _ in range(3):
    increment()
print("Counter =", counter)
