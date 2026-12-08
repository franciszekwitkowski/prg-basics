import turtle
import math

def draw_square(length, pen):
  for i in range(4):
    pen.forward(length)
    pen.right(90)
  

def draw_trangle(length, pen):
  pen.forward(length)
  pen.left(135)
  arm_length = math.sqrt((length / 2) ** 2 + (length / 2) ** 2)
  pen.forward(arm_length)
  pen.left(90)
  pen.forward(arm_length)
  

def draw_rectangle(lenght_a, lenght_b, pen):
   for i in range(2):
    pen.forward(lenght_a)
    pen.left(90)
    pen.forward(lenght_b)
    pen.left(90)


if __name__ == "__main__":
  window = turtle.Screen()
  window.bgcolor("lightgreen")
  pen = turtle.Turtle()
  length = 100
  lenght_a, lenght_b = 100, 50

  draw_rectangle(lenght_a, lenght_b, pen)
  
  pen.hideturtle()
  window.mainloop()


 