import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct

def brackets_ok(expression):
   brackets = queue.LifoQueue()

   pairs = {
      ")": "(",
      "]": "[",
      "}": "{"
   }

   for char in expression:
      if char in "([{":
         brackets.put(char)
      elif char in ")]}":
        if brackets.empty():
          return False
         
        opening = brackets.get()

        if opening != pairs[char]:
          return False
   
   return brackets.empty()#True if brackets in expression are ok of False otherwise

if brackets_ok(expression1):
    print("Brackets OK")
else:
    print("Brackets NOT OK")

if brackets_ok(expression2):
    print("Brackets OK")
else:
    print("Brackets NOT OK")

if brackets_ok(expression3):
    print("Brackets OK")
else:
    print("Brackets NOT OK")