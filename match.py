day = 4

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")

bestFruit = input("Enter best fruit ")
#print(f"I choosed {bestFruit} as my best fruit")

match bestFruit:
    case "Blueberry":
        print("I don't like blueberries")
    case "Cherry":
        print("I don't like cherry")
    case "Strawberry":
        print("Oh I love Strawberries")
    case _:
        print("My best fruit is not in the options")
    
