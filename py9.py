# ------------------------------------------------------------
# Name    : Aryan
# Roll No : 250000101020
# Assignment 4 | Question 9: sin, cos, tan
# ------------------------------------------------------------
NAME = "Aryan"
ROLL_NO = "250000101020"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

import math
angle = float(input("Enter angle in degrees: "))
rad = math.radians(angle)
print("sin =", round(math.sin(rad), 4))
print("cos =", round(math.cos(rad), 4))
print("tan =", round(math.tan(rad), 4))
