a=int(input("type a number"))
b=int(input("type another number"))
c=input("choose a symbol for a question like +,-,/,%,* etc")

if c=="+":
    print(a+b)

elif c=="-":
    print(a-b)

elif c=="/":
    print(a/b)

elif c=="%":
    print(a%b)

elif c=="*":
    print(a*b)

else:
    print("this is not a valid choice!")