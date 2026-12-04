"""greeting = "Good afternoon"
print(len(greeting))

colors = ("Red", "Green", "Blue")
print(len(colors))"""

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print("Drive")
class Plane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print("Fly")
class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print("Sail")
car1 = Car("Dodge", "Challenger")
boat1 = Boat("Kiwi", "kiwi16")
plane1 = Plane("Fly Emirates", "Emirates2016")
car1.move()
boat1.move()
plane1.move()

for x in (car1, boat1, plane1):
    x.move()
def makeItMove(obj):
    obj.move()
makeItMove(boat1)
makeItMove(car1)
makeItMove(plane1)







