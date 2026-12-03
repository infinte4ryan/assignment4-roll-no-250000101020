# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 8: GCD and LCM
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

import math
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("GCD =", math.gcd(a, b))
print("LCM =", a * b // math.gcd(a, b), "| math.lcm =", math.lcm(a, b))
