import turtle

# 1. Setup the screen background
screen = turtle.Screen()
screen.bgcolor("orange")  # Sets background screen colour

# 2. Setup the turtle
board = turtle.Turtle()
board.speed(3)
board.pensize(3)

# --- SHAPE 1: Equilateral Triangle ---
board.penup()
board.goto(-150, 100)      # Move to the top-left section
board.pendown()

board.color("black", "blue") # (Line color, Fill color)
board.begin_fill()
for _ in range(3):
    board.forward(100)
    board.left(120)        # Exterior angle for a triangle
board.end_fill()

# --- SHAPE 2: Rectangle ---
board.penup()
board.goto(50, 100)        # Move to the top-right section
board.pendown()

board.color("black", "red")
board.begin_fill()
for _ in range(2):
    board.forward(120)     # Length
    board.left(90)
    board.forward(70)      # Width
    board.left(90)
board.end_fill()

# --- SHAPE 3: Hexagon ---
board.penup()
board.goto(-50, -100)      # Move to the bottom center section
board.pendown()

board.color("black", "green")
board.begin_fill()
for _ in range(6):
    board.forward(80)
    board.left(60)         # Exterior angle for a hexagon (360 / 6)
board.end_fill()

# Keep the window open
turtle.done()