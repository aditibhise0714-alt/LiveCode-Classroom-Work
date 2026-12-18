# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:46 AM


no1=float(input("Enter the value of no1:"))
no2=float(input("Enter the value of no2:"))
division =no1 / no2
try:
    print("result")
finally:
     print("Cannot divide by Zero!")
