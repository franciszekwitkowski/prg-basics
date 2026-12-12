file_name = input("File name: ")

try: 
  with open(file_name) as file:
    text = file.read()
except FileNotFoundError:
  print(f"Hey! The file {file_name} does not exist.")

lines = text.splitlines()
lines_count = 0
for line in lines:
  lines_count += 1

characters_count = len(text)

words = text.split()
words_count = 0
for word in words:
  words_count += 1

print("Number of lines: ", lines_count)
print("Number of characters: ", characters_count)
print("Number of words:", words_count)