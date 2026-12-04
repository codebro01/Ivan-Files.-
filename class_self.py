class Car:
    def __init__(self,brand, model, year, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
    def carDetails(self):
        print(f"Car Details Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Color: {self.color}")
car1 = Car("Tesla", "Cybertruck", "2026", "White")

car1.carDetails()



