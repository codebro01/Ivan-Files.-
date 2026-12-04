def multiply(a, b, c):
    print(a * b * c)
multiply(2, 3, 4)

class Operations:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def multiply(self):
        print(self.a * self.b * self.c)

operation1 = Operations(5, 2, 3)
operation1.multiply()