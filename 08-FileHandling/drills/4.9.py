import csv

print("GRAPHIC DESIGNERS")
print("=================")

with open("it_company.csv") as file:
  reader = csv.reader(file)

  for row in reader:
    if row[2] == "Graphic Designer":
      print(f"{row[1]} {row[0]}, {row[3]}")