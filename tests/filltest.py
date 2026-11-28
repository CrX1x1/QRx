try:
    import turtle
except ImportError:
    import TURTLE as turtle
t = turtle.Turtle()
t.speed(0)
try:
    print("Initial fillcolor:", t.fillcolor())
    print("Initial pencolor:", t.pencolor())
except:
    print("Initial fillcolor:", t._fillcolor)
    print("Initial pencolor:", t._pencolor)

# Test 1: White fill
t.penup()
t.goto(-60, 60)
t.pencolor((255, 255, 255))
t.fillcolor((255, 255, 255))

try:
    print("White fillcolor:", t.fillcolor())
    print("White pencolor:", t.pencolor())
except:
    print("White fillcolor:", t._fillcolor)
    print("White pencolor:", t._pencolor)
input()
t.pendown()
t.begin_fill()
for _ in range(4):
    t.forward(50)
    t.right(90)
t.end_fill()

# Test 2: Red fill
t.penup()
t.goto(10, 60)
t.pencolor((255, 0, 0))
t.fillcolor((255, 0, 0))

try:
    print("Red fillcolor:", t.fillcolor())
    print("Red pencolor:", t.pencolor())
except:
    print("Red fillcolor:", t._fillcolor)
    print("Red pencolor:", t._pencolor)

t.pendown()
t.begin_fill()
for _ in range(4):
    t.forward(50)
    t.right(90)
t.end_fill()

# Test 3: Blue fill, green outline
t.penup()
t.goto(80, 60)
t.pencolor((0, 255, 0))
t.fillcolor((0, 0, 255))

try:
    print("Blue fillcolor:", t.fillcolor())
    print("Green pencolor:", t.pencolor())
except:
    print("Blue fillcolor:", t._fillcolor)
    print("Green pencolor:", t._pencolor)

t.pendown()
t.begin_fill()
for _ in range(4):
    t.forward(50)
    t.right(90)
t.end_fill()

t.hideturtle()
if hasattr(t, "redraw"):
    t.redraw()
