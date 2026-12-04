
try:
    print(34 + "hello")
except NameError:
    print("Hello is not defined")
except:
    print("something went wrong here")
finally:
    print('everything is fine')