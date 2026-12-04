"""
step 1. Create a class Animal with private name (use a getter @property) and a method speak() that returns "..."
step 2: Create a Dog and Cat that extend animal (use super)
step 3: Override speak in both : "woof" and "meow"
step 4: put one of each in an array, loop through it and print each name with its sound

"""
class Animal:
    def __init__(self, name):
        self.__name = name
    @property
    def getName(self):
        return self.__name
    def speak(self):
        return "..."

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    def speak(self):
        return "Woof! Woof!!"
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
    def speak(self):
        return "Meow! Meow!!"

animals = [Dog("Bingo"), Cat("Bruce"), Dog("Lucky")]
for animal in animals:
    print(f"{animal.getName}: {animal.speak()}")

