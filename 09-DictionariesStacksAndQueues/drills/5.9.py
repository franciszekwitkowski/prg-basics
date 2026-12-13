import csv

with open("province.csv", encoding="utf-8") as file:
  reader = csv.reader(file)
  next(reader)
  provinces = dict(reader)

with open("vehicle.txt") as file:
  vehicles = list(file)

origin = {}

for plate in vehicles:
  province = provinces[f"{plate[0]}"]
  if not province in origin:
    origin[province] = 1
  else:
    origin[province] += 1

for key, value in origin.items():
  print(f"{key}: {value}")