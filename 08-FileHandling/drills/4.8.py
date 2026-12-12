import re

pattern = r'.+\..{4}'

with open("files.txt") as file:
  files = file.read()

extensions_4_characters = re.findall(pattern, files)

for file in extensions_4_characters:
  print(file)