def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    a*b
def divide(a,b):
    if b==0:
        return"cannot divide by zero!"
    return a/b

while True:
    print("\n---simple calculator---")
    print("1.add")
    print("2.substract")
    print("3.multiply")
    print("4.divide")
    print("5.exit")
    choice=int(input("enter your choice:"))
    if choice=='5':
        print("Thank you! Exiting...") 
        break
    if choice in[1, 2, 3, 4,]:
        a=float(input("enter the first number :"))
        b=float(input("enter second number    :"))
        if choice==1:
            print("result:",add(a,b))
        elif choice==2:
            print("result:",subtract(a,b))
        elif choice==3:
            print("result:",multiply(a,b))
        elif choice==4:
            print("result:",divide(a,b))
    else:
        print("invalid choice")
