def add(a,b):
    print(a,"+",b,"=",a+b)
def sub(a,b):
    print(a,"-",b,"=",a-b)
def multiply(a,b):
    print(a,"*",b,"=",a*b)
def division(a,b):
    print(a,"/",b,"=",a/b)
print("welcome to the calculator")
print("enter your choice")
print("1.addition")
print("2.subraction")
print("3.multiplycation")
print("4.division")
choice=int(input("enter 1,2,3 or 4"))
one=int(input("enter your first number"))
e=int(input("enter yor second number"))
if choice==1:
    add(one,e)
elif choice==2:
    sub(one,e)

elif choice==3:
    multiply(one,e)
elif choice==4:
    division(one,e)