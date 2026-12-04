#write a function named check_even_odd that returns "even" if the number is divisible by 2
#and it returns odd if its not.

def check_even_odd(num):
    if num % 2 == 0:
        print("Number is even")
    else:
        print("Number is odd")
check_even_odd(5)