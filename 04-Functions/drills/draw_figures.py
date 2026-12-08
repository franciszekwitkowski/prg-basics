import turtle
import figures

window = turtle.Screen()
window.bgcolor("lightblue")
pen = turtle.Turtle()
pen.speed(3)



 
length = 100
lenght_a, lenght_b = 100, 50


pen.penup()
pen.goto(-200, -200)
pen.pendown()
figures.draw_square(length, pen)
pen.penup()
pen.goto(0, -300)
pen.pendown()
figures.draw_trangle(length,pen)
pen.left(135)
pen.penup()
pen.goto(200, -300)
pen.pendown()
figures.draw_rectangle(lenght_a, lenght_b, pen)
pen.penup()
pen.goto(200, 300)
pen.pendown()
figures.draw_square(length, pen)
pen.penup()
pen.goto(0, 200)
pen.pendown()
figures.draw_trangle(length,pen)
pen.left(135)
pen.penup()
pen.goto(-200, 200)
pen.pendown()
figures.draw_rectangle(lenght_a, lenght_b, pen)


pen.hideturtle()
window.mainloop()