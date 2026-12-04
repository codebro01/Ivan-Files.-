"""def add(a, b):
    print(a + b)
add(2, 3)"""
#dunder or magic methods
"""class PrintName:
    def __init__(self, name):
        self.name = name
    def showName(self):
        print(self.name)
name1 = PrintName("Ivan")
name1.showName()"""
#1. __str__(): It is a magic method that controls what is returned when the object is printed or passed to str()
"""class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"{self.age}"
person1 = Person("Ivan", 15)
print(person1)"""

#2. __eq__() : It is used to compare objects.

"""class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __eq__(self, other):
        return self.name == other.name and self.age == other.age

person1 = Person("Ivan", 15)
person2 = Person("Ivan", 15)
print(person1)
print(person2)
print(person1 == person2)"""

#3. __add__(): It helps you to customize the function of the plus(+) operator.
"""class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __add__(self, other):
        return self.age + other.age
person1 = Person("Ivan", 15)
person2 = Person("John", 30)
print(person1 + person2)"""

#4. __len__(): It controls what the len function returns

"""class School:
    def __init__(self, students):
        self.students = students
    def __len__(self):
        return len(self.students)

students = ["Ivan", "Victor", "Josh", "Michael", "John"]
school = School(students)
print(school)
print(len(school))"""


#5. __contain__():
class School:
    def __init__(self, students):
        self.students = students
    def __contains__(self, item):
        return item in self.students
students = ["Abraham", "Lincoln", "Bush", "Washington"]
school = School(students)
print(school(5))
print("Abraham" in school)








