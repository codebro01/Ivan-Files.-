car = {
        "brand" : "Mercedes",
        "Model" : "GLS",
        "year": 2026
    }
print(car['brand'])
print(len(car))
car["Model"] = "GLE"
print(car)
car["color"] = "blue"
#car.popitem()
del car["brand"]
print(car)
#car.clear()
#print(car)
copiedCar = dict(car)
print(copiedCar)



car2 = {
        "brand" : "Mercedes",
        "Model" : "GLS",
        "year": 2026,
        "more_information": {
                "steering_color": "blue",
                "car_width": "200",
                "owners": ["Trump", "Elon Musk", "Jack Dorsey"]
            }
    }
print(car2["more_information"]["car_width"])





