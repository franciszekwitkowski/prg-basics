import json

with open("dogs.json", encoding="utf-8") as file:
  data = json.load(file)

for dict in data:
  if dict["age"] <= 5:
    for key in dict:
      print(key, ":", dict[key])
    print()