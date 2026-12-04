class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age #__ means private propery
person1 = Person("John", 11)
print(person1.age)
class Student(Person):
    def __init__(self, name, age):
        Person.__init__(self, name, age)
    def printInfo(self):
        print(self.name, self.age)
student1 = Student("Benson", 15)
student1.printInfo()