class Fruit:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getColor(self):
        print("The color of the fruit is " + self.color)

mango = Fruit()
banana = Fruit("Green")
strawberry = Fruit("Red")
mango.getColor()
banana.getColor()
strawberry.getColor()





