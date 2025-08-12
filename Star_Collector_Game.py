import turtle
import random
import time


screen = turtle.Screen()
screen.title("Star Collect")
screen.bgcolor("#2c0e61")
screen.setup(width=600, height=600)
screen.tracer(0)


player = turtle.Turtle()
player.shape("turtle")
player.color('#68a158')
player.penup()  # remove pen not to draw any lines
player.speed(0)  # fastest
player.goto(0, -250)  # start from down
player.direction = "stop"



def move_left():
    player.direction = "left"
def move_right():
    player.direction = "right"
def move_up():
    player.direction = "up"
def move_down():
    player.direction = "down"


screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(move_up, "Up")
screen.onkeypress(move_down, "Down")


stars = []
for _ in range(10):
    star = turtle.Turtle()
    star.shape("circle")
    star.color("#d8fc35")
    star.shapesize(0.5)
    star.penup()
    x = random.randint(-280, 280)
    y = random.randint(-200, 250)
    star.goto(x, y)
    stars.append(star)


score = 0
score_display = turtle.Turtle()
score_display.speed(0)
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(0, 260)
score_display.write(f"score: {score}", align="center", font=("Papyrus", 18, "normal"))

while True:
    screen.update()


    if player.direction == "left":
        x = player.xcor() - 3
        player.setx(x)

    if player.direction == "right":
        x = player.xcor() + 3
        player.setx(x)
    elif player.direction == "up":
        y = player.ycor() + 3
        player.sety(y)
    elif player.direction == "down":
        y = player.ycor() - 3
        player.sety(y)


   #when hit the starts
    for star in stars:
        if player.distance(star) < 20:
            star.goto(random.randint(-280, 280), random.randint(-200, 250))
            score += 1
            score_display.clear()
            score_display.write(f"score: {score}", align="center", font=("Arial", 18, "normal"))


    if player.xcor() > 280:
        player.setx(280)

    if player.xcor() < -280:
        player.setx(-280)


    time.sleep(0.01)
