"""
I want you to lookup the call dunder method in python ("__call__()"), learn its usage and application.

Create a class called multiplier that stores a number, and allows you to call the object directly to multiply it with any new number.
"""
class Multiplier:
    def __init__(self, number):
        self.number = number
    def __call__(self, other):
        return self.number * other
double = Multiplier(10)
print(double(10))