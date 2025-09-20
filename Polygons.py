import turtle

turtle.Screen().bgcolor("Green")

board = turtle.Turtle()

# triangle
board.forward(100)

board.left(120)
board.forward(100)

board.left(120)
board.forward(100)

board.penup()

# square
board.goto(100, 100)
board.pendown()

board.forward(100)
board.left(90)

board.forward(100)
board.left(90)

board.forward(100)
board.left(90)

board.forward(100)
board.left(90)