import turtle

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolour("pink")
t.speed(0)
t.width(2)

def circle_spiral():
    d = 0.1
    for i in range(36):
        t.forward(d)
        t.right(10)
        d=d+1

def square_spiral():
    d=5
    for i in range(100):
        t.forward(d)
        t.right(10)
        d=d+5

def star_spiral():
    d=5
    for i in range():
        forward(d)
        t.right(144)
        d=d+4

print("Choose Spiral Type:")
print("1. Circle Spiral")
print("2. Square Spiral")
print("3. Star Spiral")

choice=input("Enter choice(1/2/3)")

if choice=="1":
    circle_spiral()

elif choice=="2":
    square_spiral()

elif choice=="3":
    star_spiral()

else:
    print("Wrong choice!")

turtle.done()