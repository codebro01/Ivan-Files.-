class Person:
    def __init__(self, name, age, complextion):
        self.name = name
        self.age = age
        self.complextion = complextion
    def printInfo(self):
        print(self.name, self.age, self.complextion)
person1 = Person("John Doe", 12, "Dark")
person1.printInfo()

class Student(Person):
    def __init__(self,name, age, complextion, studentClass, id):
        Person.__init__(self, name, age, complextion)
        super().__init__(studentClass, id, complextion)
        self.isPaid = True
        self.studentClass = studentClass
        self.id = id
    def printStudentInfo(self):
        print(self.studentClass, self.id, self.isPaid)

student1 = Student("Year 8", 56, "Dark", "Year 10", 234)
student1.printStudentInfo()
student1.printInfo()
