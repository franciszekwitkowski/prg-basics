import queue

equation = input("Enter equation: ")

rpn = queue.LifoQueue()

for char in equation.split():
  if char.isdigit():
    rpn.put(int(char))
  elif char == "+":
    calculation = rpn.get() + rpn.get()
    rpn.put(calculation) 
  elif char == "-":
      calculation = - rpn.get() + rpn.get()
      rpn.put(calculation)
  elif char == "*":
      calculation = rpn.get() * rpn.get()
      rpn.put(calculation)
  elif char == "/":
      calculation = 1/rpn.get() * rpn.get()
      rpn.put(calculation)
  elif char == "=":
     print(rpn.get())
  else:
     pass
