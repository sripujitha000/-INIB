
import turtle
import random

# -----------------------------
# GAME SETTINGS
# -----------------------------

screen = turtle.Screen()
screen.title("Intern Infobyte - Snake Game")
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.tracer(0)

score = 0
delay = 100
running = True
game_over = False
direction = "stop"

# -----------------------------
# CREATE SNAKE HEAD
# -----------------------------

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)

segments = [head]

# -----------------------------
# CREATE FOOD
# -----------------------------

food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# -----------------------------
# SCORE DISPLAY
# -----------------------------

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)

def update_score():
    pen.clear()
    pen.write(
        f"Score: {score}",
        align="center",
        font=("Arial", 18, "bold")
    )

update_score()

# -----------------------------
# SNAKE CONTROLS
# -----------------------------

def go_up():
    global direction
    if direction != "down":
        direction = "up"

def go_down():
    global direction
    if direction != "up":
        direction = "down"

def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

screen.listen()

screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

# -----------------------------
# MOVE SNAKE
# -----------------------------

def move():
    if direction == "up":
        head.sety(head.ycor() + 20)

    elif direction == "down":
        head.sety(head.ycor() - 20)

    elif direction == "left":
        head.setx(head.xcor() - 20)

    elif direction == "right":
        head.setx(head.xcor() + 20)

# -----------------------------
# GENERATE FOOD
# -----------------------------

def generate_food():
    while True:
        x = random.randrange(-260, 261, 20)
        y = random.randrange(-240, 241, 20)

        occupied = any(
            segment.distance(x, y) < 10
            for segment in segments
        )

        if not occupied:
            food.goto(x, y)
            break

# -----------------------------
# GAME OVER
# -----------------------------

message = turtle.Turtle()
message.speed(0)
message.color("yellow")
message.penup()
message.hideturtle()

def end_game():
    global running, game_over

    running = False
    game_over = True

    message.goto(0, 30)
    message.write(
        "GAME OVER!",
        align="center",
        font=("Arial", 28, "bold")
    )

    message.goto(0, -15)
    message.write(
        f"Final Score: {score}",
        align="center",
        font=("Arial", 18, "normal")
    )

    message.goto(0, -55)
    message.write(
        "Press R to Restart",
        align="center",
        font=("Arial", 14, "normal")
    )

    screen.update()

# -----------------------------
# RESTART GAME
# -----------------------------

def restart():
    global score, delay, direction, running, game_over

    if not game_over:
        return

    for segment in segments[1:]:
        segment.hideturtle()

    segments.clear()
    segments.append(head)

    head.goto(0, 0)
    direction = "stop"

    score = 0
    delay = 100
    running = True
    game_over = False

    message.clear()
    generate_food()
    update_score()

    game_loop()

screen.onkey(restart, "r")
screen.onkey(restart, "R")

# -----------------------------
# MAIN GAME LOOP
# -----------------------------

def game_loop():

    global score, delay

    if not running:
        return

    # Save previous tail position
    old_tail = segments[-1].position()

    # Move body segments
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    # Move head
    move()

    # Check wall collision
    if (
        head.xcor() > 280 or
        head.xcor() < -280 or
        head.ycor() > 280 or
        head.ycor() < -280
    ):
        end_game()
        return

    # Check self collision
    for segment in segments[1:]:
        if head.distance(segment) < 10:
            end_game()
            return

    # Check food collision
    if head.distance(food) < 20:

        score += 10
        update_score()

        # Add a new snake segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        new_segment.goto(old_tail)

        segments.append(new_segment)

        generate_food()

        # Increase speed gradually
        delay = max(50, delay - 2)

    screen.update()

    screen.ontimer(game_loop, delay)

# -----------------------------
# START GAME
# -----------------------------

generate_food()
game_loop()

screen.mainloop()
