a = 30
b = 50

if a > b or b > a:
    print("a is greater than b")
elif b == a:
    print("b equals a")
elif b >= a:
    print('something')
else:
    print("b is greater than a")

x = 200
y = 33
z = 500

if x > y or x > z:
    print("At least one of the conditions is True")
    
if x > y and x > z:
    print("Both conditions are True")