import mymath

while True:
    print("\n---MAIN MENU---")
    print("1.factorial")
    print("2.cheak prime number")
    print("3.reverse number")
    print("4.exit")

    choice=int(input("enter your choice :"))
    if choice==1:
        n=int(input("enter your choice :"))
        print("factorial:",mymath.factorial(n))
    elif choice==2:
        n=int(input("enter a number:"))
        if mymath.is_prime(n):
            print("it is a prime number")
        else:
            print("it is not a prime number")

    elif choice==3:
        n=int(input("enter a number :"))
        print("reverse:",mymath.reverse_number(n))
    elif choice==4:
        print("program exited")
        break
    else:
        print("invalid choice")