class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

class Human:
    def __init__(self, race, complextion, country, age):
        self.race = race
        self.complextion = complextion
        self.country = country
        self.age = age
    def getAge(self):
        self.age += 5
        print(self.age)

human1 = Human("Black", "Dark", "Nigeria", 10)
print(human1.race)
print(human1.complextion)
print(human1.country)
human1.getAge()
human1.getAge()
human1.getAge()


human2 = Human("White", "Light", "Canada", 50)
print(human2.race)
print(human2.complextion)
print(human2.country)
human2.getAge()
human2.getAge()
human2.getAge()
