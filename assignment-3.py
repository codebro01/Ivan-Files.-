#part 1
friends = {
        "friend1": {
            "name": "Michael",
            "age" : 11,
            "class": "Year 12"
            },
        "friend2": {
            "name": "John",
            "age" : 12,
            "class": "Year 12"
            }
    }
#1. print the age of friend 2
#2. change the age and class of friend 2 to 13 and Year 13 respectively, then print
#3. clear the friends dictionary
friends["friend1"]["age"] = 50
friends["friend1"]["class"] = "Year 5"
print(friends)

#Part 2.

dola = 20
mic = 15
john = 17


#1. using if condition check who is older and print its values in the shell.
#2. using the Or logical operator check whether dolaAge or micAge is greater than johnAgef

if dola > mic and dola > john:
    print("Dola is older than Mic and John")
    if mic == 15:
        print("hooray mic is 15")
        
            
elif mic > dola and mic > john:
    print("Mic is older than Dola and John")
    
else:
    print("John is older than Dola and Mic")




