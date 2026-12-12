count = 0 
with open("pets.txt", "r") as file:
  text = file.read()
  words = text.split()

for word in words:
  count += 1

print(text)
print(count)