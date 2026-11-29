a = int(input("Make your choice !\n 1. Largest of 3 numbers \n 2. Print sum of the numbers \n 3. Reverse the number \n"))
match (a):
    case 1 :
        a = int(input("Enter the 1st numbers !"))
        b = int(input("Enter the 2nd numbers !"))
        c = int(input("Enter the 3rd numbers !"))
        if(a>b and a>c):
            print(a , " is the largest number !")
        if(b>a and b>c):
            print(b , " is the largest number !")
        if(c>a and c>b):
            print(c , " is the largest number !")
    case 2 :
          num = int(input("Enter the number !"))
          sum=0
          while(num>0):
              sum = sum + num%10
              num//=10
          print("The sum of the digits = ", sum)
    case 3 : 
        num_rev = int(input("Enter the number !"))
        rev = 0
        while(num_rev>0):
                rev = rev*10 + num_rev%10
                num_rev//=10
        print("The reverse of the number = ", rev)