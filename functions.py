#def getName(name):
  #  print(f"The name entered is {name}")

#getName("Ivan")
  
temp1 = 77
celcius1 = temp1 - 273
print(celcius1)

temp2 = 230
celcius2 = temp2 - 273
print(celcius2)

temp3 = 700
celcius3 = temp3 - 273
print(celcius3)


def kelvinToCelciusConverter(kel):
    print(kel - 273)
    print('hello')

kelvinToCelciusConverter(400)
kelvinToCelciusConverter(45)

def fullName(fname = "Mic", mname = "Bowen", lname = "Sam" ):
    print(f"{fname} {mname} {lname}")
    
fullName()


def loopFruits(fruits):
    for fruit in fruits:
        return(f"I love {fruit}")
favouriteFruits = ["apple", "strawberry", "pawpaw"]
print(loopFruits(favouriteFruits))

def add(x, y):
    return x + y

result = add(2, 3)
print(result)
result2 = add(result, result)
print(result2)

def returnList():
    return [" Blue", "Red", "Violet"]
listValues = returnList()
print(listValues)








