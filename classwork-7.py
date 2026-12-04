from datetime import datetime

"""
1. Print todays date in the format 2026-Nov-20
2. Using the math module find the sqrt of 100
"""
now = datetime.now().strftime("%y-%B-%d")
print(now)