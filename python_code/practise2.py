a=int(input("pick a number"))
b=int(input("pick another number"))
c=input("pick a symbol you will use for this quotation %,*,-,/,+ etc")

if c=="+":
    print(a+b)

elif c=="-":
    print(a-b)

elif c=="%":
    print(a%b)

elif c=="*":
    print(a*b)

elif c=="/":
    print(a/b)

else:
    print("this is not a valid choice")