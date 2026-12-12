file_name = "it_company.csv"

count = 0

with open(file_name) as file:
  for line in file:
    print(line.strip())
    count += 1

    if count % 5 == 0:
      input("Press Enter...")

    