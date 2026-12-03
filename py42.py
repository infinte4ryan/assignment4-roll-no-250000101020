# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 42: Module with add, sub, mul, div
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

import calc_module as calc
a, b = 20, 4
print("Add =", calc.add(a, b))
print("Sub =", calc.subtract(a, b))
print("Mul =", calc.multiply(a, b))
print("Div =", calc.divide(a, b))
