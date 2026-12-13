import queue

def reverse(text):
  original = queue.LifoQueue()
  reverse = ""
  for char in text:
    original.put(char)

  while not original.empty():
    reverse += original.get()

  return reverse

if __name__ == "__main__":
  text = input("Enter text: ")
  print(reverse(text))