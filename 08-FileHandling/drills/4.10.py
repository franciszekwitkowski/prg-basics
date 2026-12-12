import csv


with open("clothing.csv") as file:
  reader = csv.reader(file)

  for row in reader:
    try:
      if float(row[5]) < 60 and float(row[6]) < 40:
        print(row[1])
    except ValueError:
      pass
