import turtle
import math

screen = turtle.Screen()
screen.setup(800, 900)
screen.bgcolor("#87CEEB")  # light blue background like the image
screen.title("Dora Explorer - python turtle graphics")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def oval(cx, cy, rx, ry, fill, outline=None, width=2, tilt=0):
    if outline is None:
        outline = fill
    t.pensize(width)
    t.pencolor(outline)
    t.fillcolor(fill)
    t.begin_fill()
    steps = 60
    for i in range(steps + 1):
        a = 2 * math.pi * i / steps
        px = rx * math.cos(a)
        py = ry * math.sin(a)
        rx2 = px * math.cos(tilt) - py * math.sin(tilt)
        ry2 = px * math.sin(tilt) + py * math.cos(tilt)
        if i == 0:
            move(cx + rx2, cy + ry2)
        else:
            t.goto(cx + rx2, cy + ry2)
    t.end_fill()

def circle(cx, cy, r, fill, outline=None, width=2):
    oval(cx, cy, r, r, fill, outline, width)

def line(x1, y1, x2, y2, color, width):
    t.pensize(width)
    t.pencolor(color)
    move(x1, y1)
    t.goto(x2, y2)

def poly(points, fill, outline=None, width=2):
    if outline is None:
        outline = fill
    t.pensize(width)
    t.pencolor(outline)
    t.fillcolor(fill)
    move(*points[0])
    t.begin_fill()
    for p in points[1:]:
        t.goto(*p)
    t.end_fill()

# =================================
# 1. BACKPACK (purple straps & bag behind)
# =================================
# backpack body behind shoulders
oval(0, -20, 82, 95, "#7E57C2", "#4A148C", 2)
# straps over shoulders
poly([(-55, 10), (-42, 15), (-38, -55), (-52, -58)], "#673AB7", "#4A148C", 1)
poly([(55, 10), (42, 15), (38, -55), (52, -58)], "#673AB7", "#4A148C", 1)

# =================================
# 2. LEGS + SOCKS + SNEAKERS
# =================================
# legs (tan)
line(-28, -215, -28, -305, "#C68642", 22)
line(28, -215, 28, -305, "#C68642", 22)

# white socks
line(-28, -285, -28, -315, "white", 22)
line(28, -285, 28, -315, "white", 22)

# pink sneakers
oval(-38, -325, 34, 16, "#F06292", "#AD1457", 2)
oval(38, -325, 34, 16, "#F06292", "#AD1457", 2)
# white soles & toe caps
oval(-42, -338, 34, 8, "white", "white", 1)
oval(42, -338, 34, 8, "white", "white", 1)
# white laces
line(-48, -320, -24, -320, "white", 3)
line(24, -320, 48, -320, "white", 3)

# =================================
# 3. ORANGE SHORTS
# =================================
poly([(-60, -120), (60, -120), (68, -205), (10, -210),
      (0, -165), (-10, -210), (-68, -205)], "#FF8C00", "#B35C00", 2)

# =================================
# 4. PINK SHIRT
# =================================
poly([(-62, -10), (62, -10), (58, -120), (-58, -120)], "#F48FB1", "#AD1457", 2)
# collar
oval(0, -8, 26, 10, "#F48FB1", "#AD1457", 2)

# =================================
# 5. ARMS
# =================================
# RIGHT ARM (holding map - down/inward)
line(60, -30, 95, -70, "#C68642", 18)
line(95, -70, 85, -105, "#C68642", 16)
circle(84, -108, 12, "#C68642", "#8D5524", 1)

# LEFT ARM (waving up)
line(-60, -30, -105, -55, "#C68642", 18)
line(-105, -55, -135, -20, "#C68642", 18)
# waving hand with fingers
circle(-140, -15, 16, "#C68642", "#8D5524", 1)
line(-150, -25, -158, -42, "#C68642", 7)  # thumb
line(-150, -8, -162, -10, "#C68642", 7)   # finger 1
line(-142, 0, -148, 8, "#C68642", 7)      # finger 2
line(-132, 0, -130, 10, "#C68642", 7)     # finger 3
line(-125, -8, -118, -2, "#C68642", 7)    # finger 4

# =================================
# 6. WORLD MAP (in front of shirt)
# =================================
# map paper (folded trapezoid, light blue)
poly([(-65, -85), (45, -75), (55, -135), (-55, -145)], "#B3E5FC", "#0277BD", 2)
# map fold line
line(-5, -80, 0, -140, "#0277BD", 2)
# green continents
poly([(-50, -95), (-35, -88), (-28, -105), (-45, -112)], "#66BB6A", "#2E7D32", 1)
poly([(-20, -90), (5, -85), (10, -102), (-15, -108)], "#66BB6A", "#2E7D32", 1)
poly([(20, -88), (38, -82), (42, -95), (25, -102)], "#66BB6A", "#2E7D32", 1)
poly([(-40, -120), (-20, -115), (-15, -132), (-38, -136)], "#66BB6A", "#2E7D32", 1)
poly([(15, -112), (35, -108), (38, -124), (18, -128)], "#66BB6A", "#2E7D32", 1)

# =================================
# 7. HEAD (large chibi oval)
# =================================
# ears
oval(-88, 75, 18, 24, "#E0A96D", "#8D5524", 2)
oval(88, 75, 18, 24, "#E0A96D", "#8D5524", 2)

# face
oval(0, 85, 95, 88, "#E0A96D", "#8D5524", 2)

# =================================
# 8. HAIR (dark brown bob + bangs)
# =================================
# main hair cap
oval(0, 110, 108, 95, "#3B2314", "#2B160C", 2)
# left bob lock
oval(-98, 55, 26, 65, "#3B2314", "#2B160C", 2)
# right bob lock
oval(98, 55, 26, 65, "#3B2314", "#2B160C", 2)

# bangs (front hair over forehead)
t.pensize(2)
t.pencolor("#2B160C")
t.fillcolor("#3B2314")
move(-92, 130)
t.begin_fill()
t.goto(-80, 175)
t.goto(-40, 190)
t.goto(0, 195)
t.goto(40, 190)
t.goto(80, 175)
t.goto(92, 130)
# jagged bangs edge
t.goto(72, 145)
t.goto(55, 125)
t.goto(35, 142)
t.goto(15, 122)
t.goto(-5, 140)
t.goto(-25, 120)
t.goto(-45, 142)
t.goto(-65, 125)
t.goto(-82, 145)
t.goto(-92, 130)
t.end_fill()

# hair shine highlight
oval(-35, 165, 22, 8, "#5D4037", "#5D4037", 1, tilt=0.3)
oval(25, 168, 18, 7, "#5D4037", "#5D4037", 1, tilt=-0.2)

# =================================
# 9. BIG CARTOON EYES
# =================================
# left eye white
oval(-35, 95, 24, 26, "white", "#2B160C", 2)
# right eye white
oval(35, 95, 24, 26, "white", "#2B160C", 2)

# big dark brown irises
oval(-35, 93, 16, 19, "#4E342E", "#2B160C", 1)
oval(35, 93, 16, 19, "#4E342E", "#2B160C", 1)

# black pupils
oval(-35, 93, 10, 13, "#1A0F0A", "#1A0F0A", 1)
oval(35, 93, 10, 13, "#1A0F0A", "#1A0F0A", 1)

# big white sparkle highlights
circle(-40, 102, 6, "white", "white", 1)
circle(30, 102, 6, "white", "white", 1)
circle(-29, 86, 3, "white", "white", 1)
circle(41, 86, 3, "white", "white", 1)

# eyelashes
line(-55, 108, -62, 114, "#2B160C", 2)
line(55, 108, 62, 114, "#2B160C", 2)

# =================================
# 10. EYEBROWS
# =================================
t.pensize(4)
t.pencolor("#2B160C")
move(-55, 125)
t.setheading(25)
t.circle(30, 45)
move(55, 125)
t.setheading(155)
t.circle(-30, 45)

# =================================
# 11. NOSE
# =================================
oval(0, 78, 4, 3, "#C68642", "#8D5524", 1)

# =================================
# 12. CHEEKS
# =================================
oval(-62, 72, 14, 8, "#F4A6A6", "#F4A6A6", 1)
oval(62, 72, 14, 8, "#F4A6A6", "#F4A6A6", 1)

# =================================
# 13. SMILE (open happy mouth with teeth)
# =================================
# mouth dark background
t.pensize(2)
t.pencolor("#8B0000")
t.fillcolor("#C62828")
move(-28, 62)
t.begin_fill()
t.setheading(-65)
t.circle(32, 130)
t.goto(-28, 62)
t.end_fill()

# white teeth
t.pencolor("#8B0000")
t.fillcolor("white")
move(-22, 64)
t.begin_fill()
t.goto(22, 64)
t.goto(16, 52)
t.goto(-16, 52)
t.goto(-22, 64)
t.end_fill()

# tongue (little pink)
oval(0, 45, 14, 6, "#F48FB1", "#F48FB1", 1)

turtle.done()