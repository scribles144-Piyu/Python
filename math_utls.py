num = int(input("Enter the number : "))

def is_prime(a):
    count=0
    for i in range(1,a+1):
        if a%i == 0:
            count+=1
    if count==2:
        print("Given Number is Prime !\n")
    else:
        print("Given number is Non-Prime !")

def factorial(b):
    fact = 1
    for i in range(1,b+1):
        fact = fact*i
    return fact


def convert_to_binary(c):
    str = ""
    if(c%2!=0):
        str = '0' + str
    while(c>0):
        if(c%2==0):
            str = '0' + str
            c//=2
        else:
            str = '1' + str
            c//=2
    cbin = int(str)
    return cbin


print(is_prime(num))
print(factorial(num))
print(convert_to_binary(num))