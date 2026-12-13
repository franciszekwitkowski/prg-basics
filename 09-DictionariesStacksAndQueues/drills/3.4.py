import queue

number = int(input("Natural Number: "))

binary_number = queue.LifoQueue()

while number != 0:
  rest = number % 2
  binary_number.put(rest)
  number = number // 2

print("Binary number: ", end="")
while not binary_number.empty():
  print(binary_number.get(), end="")