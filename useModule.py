import myModule
import scope as myScope
import platform

myModule.greeting("Ivan")
print(myModule.person["lname"])
myScope.printX()
x = platform.system()
y = dir(platform)
z = dir(myModule)


print(x)
print(y)
print(z)